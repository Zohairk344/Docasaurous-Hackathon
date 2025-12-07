import logging
from fastapi import FastAPI, Request, Response, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from backend.src.core.exceptions import DetailedHTTPException
from backend.src.api import api_router # Corrected: Import api_router

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Physical AI & Humanoid Robotics Textbook Platform API",
    description="Backend API for personalized content, RAG, and translation services.",
    version="0.1.0",
)

# Configure CORS
origins_str = os.getenv("FRONTEND_CORS_ORIGINS", "")
origins = [origin.strip() for origin in origins_str.split(',') if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(DetailedHTTPException)
async def detailed_http_exception_handler(request: Request, exc: DetailedHTTPException):
    logger.error(f"DetailedHTTPException caught: {exc.detail} - {exc.extra_detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "message": exc.detail, "details": exc.extra_detail},
        headers=exc.headers,
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"HTTPException caught: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"status": "error", "message": exc.detail},
        headers=exc.headers,
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.exception(f"Unhandled exception caught: {exc}") # Log the full traceback
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={"status": "error", "message": "An unexpected server error occurred."},
    )

@app.get("/") # Corrected: Re-added the root endpoint
async def root():
    logger.info("Root endpoint accessed.")
    return {"message": "Hello from FastAPI backend!"}

app.include_router(api_router) # Corrected: Ensure this is added, not replacing other routes
