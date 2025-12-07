from fastapi import APIRouter, Depends, HTTPException, status
from typing import Annotated
import os
import requests
import json
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, Filter, FieldCondition, MatchValue, PointStruct
from qdrant_client.models import ScoredPoint
from pydantic import BaseModel

from backend.src.models.base import APIResponse

router = APIRouter(prefix="/rag", tags=["rag"])

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") # Using Gemini for embeddings as per user
GEMINI_API_EMBEDDING_URL = f"https://generativelanguage.googleapis.com/v1beta/models/embedding-001:embedContent?key={GEMINI_API_KEY}"
COLLECTION_NAME = "textbook_content"

# Initialize Qdrant Client
qdrant_client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# --- Embedding Function ---
def get_embedding(text: str) -> list[float]:
    if not GEMINI_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Gemini API key not configured for embeddings."
        )
    
    headers = {
        "Content-Type": "application/json",
    }
    data = {
        "model": {"name": "embedding-001"},
        "content": {"parts": [{"text": text}]},
    }
    
    try:
        response = requests.post(GEMINI_API_EMBEDDING_URL, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        embedding = response.json()["embedding"]["values"]
        return embedding
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error calling Gemini Embedding API: {e}"
        )
    except (KeyError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected Gemini Embedding API response format: {e}, Response: {response.json() if response else 'N/A'}"
        )

# Pydantic model for incoming RAG query
class RAGQuery(BaseModel): # Changed from APIResponse to BaseModel
    query: str

# Pydantic model for incoming RAG query with selection context
class RAGSelectionQuery(BaseModel):
    query: str
    context: str

# Pydantic model for RAG response
class RAGResponseData(BaseModel): # Changed from APIResponse to BaseModel
    query: str
    answer: str
    sources: list[dict] # e.g., [{"chapter_id": "module1-ros2", "chunk_index": 5}]

@router.post("/ask", response_model=APIResponse[RAGResponseData])
async def ask_rag(
    rag_query: RAGQuery
):
    if not QDRANT_URL or not QDRANT_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Qdrant not configured."
        )
    
    if not rag_query.query:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Query cannot be empty."
        )

    # 1. Get query embedding
    query_embedding = get_embedding(rag_query.query)

    # 2. Search Qdrant
    try:
        search_result: list[ScoredPoint] = qdrant_client.search(
            collection_name=COLLECTION_NAME,
            query_vector=query_embedding,
            limit=3, # Retrieve top 3 relevant chunks
            with_payload=True,
            query_filter=None # No specific filter for general ask
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error searching Qdrant: {e}"
        )

    if not search_result:
        return APIResponse(data=RAGResponseData(query=rag_query.query, answer="No relevant information found.", sources=[]))
    
    # 3. Assemble context
    context_chunks = [point.payload["content"] for point in search_result if point.payload]
    sources = [{"chapter_id": point.payload.get("chapter_id"), "chunk_index": point.payload.get("chunk_index")} 
               for point in search_result if point.payload]
    
    context_text = "\n\n".join(context_chunks)

    # 4. Generate answer using LLM
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    gemini_api_generate_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={gemini_api_key}"

    if not gemini_api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Gemini API key not configured for generation."
        )

    generate_prompt = (
        f"Based on the following context, answer the query. If the answer is not in the context, state 'No relevant information found in provided context.'\n\n"
        f"Context:\n{context_text}\n\n"
        f"Query: {rag_query.query}\n"
        f"Answer:"
    )

    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "contents": [
            {
                "parts": [
                    {"text": generate_prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(gemini_api_generate_url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        response_json = response.json()
        llm_answer = response_json['candidates'][0]['content']['parts'][0]['text']
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error calling Gemini Generation API: {e}"
        )
    except (KeyError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected Gemini Generation API response format: {e}, Response: {response_json}"
        )

    return APIResponse(data=RAGResponseData(query=rag_query.query, answer=llm_answer, sources=sources))

@router.post("/ask-selection", response_model=APIResponse[RAGResponseData])
async def ask_rag_selection(
    rag_query: RAGSelectionQuery
):
    if not QDRANT_URL or not QDRANT_API_KEY:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Qdrant not configured."
        )
    
    if not rag_query.query or not rag_query.context:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Query and context cannot be empty."
        )

    # 1. Get embedding for the selected text (context) for a more focused search
    context_embedding = get_embedding(rag_query.context)

    # 2. Search Qdrant, prioritizing chunks similar to the selected context
    try:
        search_result: list[ScoredPoint] = qdrant_client.search(
            collection_name=COLLECTION_NAME,
            query_vector=context_embedding, # Use context embedding for primary search
            limit=5, # Retrieve more chunks to ensure good context
            with_payload=True,
            # Optionally, you could filter by chapter_id if known from frontend
            # query_filter=Filter(
            #    must=[FieldCondition(key="chapter_id", match=MatchValue(value="some_chapter_id"))]
            # )
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error searching Qdrant: {e}"
        )

    # Combine selected context with retrieved chunks
    retrieved_chunks = [point.payload["content"] for point in search_result if point.payload]
    combined_context = "Selected Text:\n" + rag_query.context + "\n\nRelevant Information:\n" + "\n\n".join(retrieved_chunks)
    
    sources = [{"chapter_id": point.payload.get("chapter_id"), "chunk_index": point.payload.get("chunk_index")} 
               for point in search_result if point.payload]

    # 3. Generate answer using LLM
    gemini_api_key = os.getenv("GEMINI_API_KEY")
    gemini_api_generate_url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={gemini_api_key}"

    if not gemini_api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Gemini API key not configured for generation."
        )

    generate_prompt = (
        f"Based on the following combined context, answer the query. Prioritize information from the 'Selected Text'. "
        f"If the answer is not in the provided combined context, state 'No relevant information found in provided context.'\n\n"
        f"Combined Context:\n{combined_context}\n\n"
        f"Query: {rag_query.query}\n"
        f"Answer:"
    )

    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "contents": [
            {
                "parts": [
                    {"text": generate_prompt}
                ]
            }
        ]
    }

    try:
        response = requests.post(gemini_api_generate_url, headers=headers, data=json.dumps(data))
        response.raise_for_status()
        response_json = response.json()
        llm_answer = response_json['candidates'][0]['content']['parts'][0]['text']
    except requests.exceptions.RequestException as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error calling Gemini Generation API: {e}"
        )
    except (KeyError, IndexError) as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Unexpected Gemini Generation API response format: {e}, Response: {response_json}"
        )

    return APIResponse(data=RAGResponseData(query=rag_query.query, answer=llm_answer, sources=sources))
