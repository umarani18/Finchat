"""
Mutual Fund Suggestion System - FastAPI Backend
An educational tool for getting accurate mutual fund suggestions based on user prompts.
"""

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import logging
from datetime import datetime
import uvicorn

from agents.mf_agent import MutualFundAgent
from models.recommendation import MutualFundRecommendation, SuggestionResponse
from services.mf_service import MutualFundService
from utils.logger import setup_logger

# Setup logging
logger = setup_logger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Mutual Fund Suggestion System",
    description="Educational tool for mutual fund recommendations using AI",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
mf_service = None
mf_agent = None


class UserQuery(BaseModel):
    """User query model - only prompt is required"""
    prompt: str = Field(..., min_length=10, max_length=2000, description="User's investment query")


class HealthCheck(BaseModel):
    """Health check response model"""
    status: str
    timestamp: str
    version: str


@app.on_event("startup")
async def startup_event():
    """Initialize services on startup"""
    global mf_service, mf_agent
    logger.info("=" * 60)
    logger.info("🚀 Starting Mutual Fund Suggestion System")
    logger.info("=" * 60)
    
    try:
        logger.info("Initializing MutualFundService...")
        mf_service = MutualFundService()
        logger.info("✓ MutualFundService initialized")
        
        logger.info("Initializing MutualFundAgent...")
        mf_agent = MutualFundAgent(mf_service)
        logger.info("✓ MutualFundAgent initialized")
        
        logger.info("=" * 60)
        logger.info("✅ All services initialized successfully!")
        logger.info("=" * 60)
        logger.info("📡 API running on: http://localhost:8000")
        logger.info("📚 API docs at: http://localhost:8000/docs")
        logger.info("=" * 60)
    except Exception as e:
        logger.error(f"❌ Error initializing services: {str(e)}")
        logger.error("Continuing with limited functionality...")
        # Don't raise - allow server to start with limited features


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    logger.info("Shutting down Mutual Fund Suggestion System")


@app.get("/health", response_model=HealthCheck)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "1.0.0"
    }


@app.post("/api/v1/suggest", response_model=SuggestionResponse)
async def get_suggestions(query: UserQuery):
    """
    Get mutual fund suggestions based on user prompt ONLY.
    
    Simply provide your investment query and the system will:
    1. Fetch ALL mutual funds from MFAPI
    2. Pass them to Groq Llama 4 Maverick for analysis
    3. Return 3 best-suited recommendations
    
    Returns: 3 mutual fund recommendations with detailed explanations.
    Educational tool - not financial advice.
    """
    if not mf_agent:
        raise HTTPException(
            status_code=500,
            detail="Agent not initialized"
        )
    
    try:
        logger.info(f"\n{'='*80}")
        logger.info(f"📨 New Request: {query.prompt[:60]}...")
        logger.info(f"{'='*80}")
        
        # Get recommendations using ONLY the prompt
        recommendations = await mf_agent.get_recommendations(
            user_prompt=query.prompt
        )
        
        response = SuggestionResponse(
            status="success",
            recommendations=recommendations,
            timestamp=datetime.utcnow().isoformat(),
            educational_note="This is an educational tool using AI analysis of 2000+ mutual funds. Please consult a financial advisor before investing.",
            total_recommendations=len(recommendations)
        )
        
        logger.info(f"✅ Sent {len(recommendations)} recommendations")
        logger.info(f"{'='*80}\n")
        
        return response
        
    except Exception as e:
        logger.error(f"❌ Error: {str(e)}")
        import traceback
        logger.error(traceback.format_exc())
        raise HTTPException(
            status_code=500,
            detail=f"Error generating suggestions: {str(e)}"
        )


@app.get("/api/v1/mutual-funds")
async def list_mutual_funds(category: Optional[str] = None, limit: int = 10):
    """Get list of mutual funds, optionally filtered by category"""
    if not mf_service:
        raise HTTPException(
            status_code=500,
            detail="Service not initialized"
        )
    
    try:
        funds = await mf_service.get_mutual_funds(category=category, limit=limit)
        return {
            "status": "success",
            "count": len(funds),
            "funds": funds
        }
    except Exception as e:
        logger.error(f"Error fetching mutual funds: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching mutual funds: {str(e)}"
        )


@app.get("/api/v1/fund-details/{fund_code}")
async def get_fund_details(fund_code: str):
    """Get detailed information about a specific mutual fund"""
    if not mf_service:
        raise HTTPException(
            status_code=500,
            detail="Service not initialized"
        )
    
    try:
        fund_details = await mf_service.get_fund_details(fund_code)
        return {
            "status": "success",
            "fund": fund_details
        }
    except Exception as e:
        logger.error(f"Error fetching fund details: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching fund details: {str(e)}"
        )


@app.get("/api/v1/categories")
async def get_fund_categories():
    """Get available mutual fund categories"""
    if not mf_service:
        raise HTTPException(
            status_code=500,
            detail="Service not initialized"
        )
    
    try:
        categories = await mf_service.get_categories()
        return {
            "status": "success",
            "categories": categories
        }
    except Exception as e:
        logger.error(f"Error fetching categories: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error fetching categories: {str(e)}"
        )


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
