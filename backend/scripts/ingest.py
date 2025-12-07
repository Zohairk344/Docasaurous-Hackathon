import os
import qdrant_client
from qdrant_client.http.models import Distance, VectorParams
import requests
import json
import markdown
import re
from uuid import uuid4

# --- Configuration ---
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") # Using Gemini for embeddings as per user
GEMINI_API_EMBEDDING_URL = f"https://generativelanguage.googleapis.com/v1beta/models/embedding-001:embedContent?key={GEMINI_API_KEY}"
COLLECTION_NAME = "textbook_content"
DOCS_DIR = "frontend/docs" # Path to Docusaurus docs

# --- Qdrant Client ---
qdrant_client = qdrant_client.QdrantClient(
    url=QDRANT_URL,
    api_key=QDRANT_API_KEY,
)

# --- Embedding Function ---
def get_embedding(text: str) -> list[float]:
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY environment variable not set.")
    
    headers = {
        "Content-Type": "application/json",
    }
    data = {
        "model": {"name": "embedding-001"},
        "content": {"parts": [{"text": text}]},
    }
    
    response = requests.post(GEMINI_API_EMBEDDING_URL, headers=headers, data=json.dumps(data))
    response.raise_for_status()
    embedding = response.json()["embedding"]["values"]
    return embedding

# --- Markdown Utilities ---
def chunk_markdown(markdown_content: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    # Very basic chunking for demonstration. A real chunker would be more sophisticated.
    # Split by headings or paragraphs for better semantic chunks.
    text = re.sub(r'```.*?```', '', markdown_content, flags=re.DOTALL) # Remove code blocks for plain text chunking
    text = re.sub(r'<.*?>', '', text) # Remove HTML tags
    text = markdown.markdown(text) # Convert markdown to plain text

    chunks = []
    words = text.split()
    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
    return chunks

def load_markdown_files(directory: str) -> dict[str, str]:
    docs = {}
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".md") or file.endswith(".mdx"):
                file_path = os.path.join(root, file)
                relative_path = os.path.relpath(file_path, directory)
                chapter_id = os.path.splitext(relative_path)[0].replace("\\\\", "/") # Use / for chapter_id
                with open(file_path, "r", encoding="utf-8") as f:
                    docs[chapter_id] = f.read()
    return docs

# --- Main Ingestion Logic ---
def ingest_documents():
    print(f"Loading markdown files from {DOCS_DIR}...")
    markdown_docs = load_markdown_files(DOCS_DIR)
    print(f"Found {len(markdown_docs)} markdown files.")

    # Ensure collection exists
    try:
        qdrant_client.recreate_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=768, distance=Distance.COSINE), # Gemini embedding-001 is 768-dim
        )
        print(f"Collection '{COLLECTION_NAME}' recreated.")
    except Exception as e:
        print(f"Could not recreate collection (might already exist): {e}")
        # If collection exists, we might want to update or delete existing points
        # For simplicity, this example always recreates

    points = []
    for chapter_id, content in markdown_docs.items():
        chunks = chunk_markdown(content)
        print(f"Chunking chapter '{chapter_id}' into {len(chunks)} chunks.")

        for i, chunk in enumerate(chunks):
            try:
                embedding = get_embedding(chunk)
                points.append(
                    qdrant_client.models.PointStruct(
                        id=str(uuid4()),
                        vector=embedding,
                        payload={
                            "chapter_id": chapter_id,
                            "chunk_index": i,
                            "content": chunk
                        },
                    )
                )
            except Exception as e:
                print(f"Error getting embedding for chunk in '{chapter_id}': {e}")
                continue
    
    if points:
        print(f"Uploading {len(points)} points to Qdrant collection '{COLLECTION_NAME}'...")
        qdrant_client.upload_points(
            collection_name=COLLECTION_NAME,
            points=points
        )
        print("Ingestion complete.")
    else:
        print("No points to upload.")

if __name__ == "__main__":
    ingest_documents()
