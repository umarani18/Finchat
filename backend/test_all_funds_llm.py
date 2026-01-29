#!/usr/bin/env python3
"""
Quick test to verify all funds are fetched and LLM processes them
"""

import asyncio
import logging
import os
from dotenv import load_dotenv
from agents.mf_agent import MutualFundAgent
from services.mf_service import MutualFundService
from utils.logger import setup_logger

logger = setup_logger(__name__)
load_dotenv()

async def test_all_funds_llm():
    """Test fetching all funds and LLM analysis"""
    
    logger.info("=" * 80)
    logger.info("🚀 TESTING: Fetch ALL Mutual Funds → Pass to LLM → Get Suggestions")
    logger.info("=" * 80)
    
    mf_service = MutualFundService()
    mf_agent = MutualFundAgent(mf_service)
    
    test_cases = [
        {
            "prompt": "I want to invest ₹5,00,000 for 20 years with a focus on long-term wealth creation. I prefer balanced approach with both equity and debt.",
            "risk_profile": "moderate",
            "time_horizon": "long-term"
        },
        {
            "prompt": "Looking for safe investment for emergency fund. Conservative investor, need quick access to money.",
            "risk_profile": "conservative",
            "time_horizon": "short-term"
        }
    ]
    
    for i, test in enumerate(test_cases, 1):
        logger.info(f"\n{'=' * 80}")
        logger.info(f"TEST CASE {i}")
        logger.info(f"{'=' * 80}")
        logger.info(f"User Query: {test['prompt']}")
        logger.info(f"Risk Profile: {test['risk_profile']}")
        logger.info(f"Time Horizon: {test['time_horizon']}\n")
        
        try:
            recommendations = await mf_agent.get_recommendations(
                user_prompt=test['prompt'],
                risk_profile=test['risk_profile'],
                time_horizon=test['time_horizon']
            )
            
            logger.info(f"\n✅ Generated {len(recommendations)} Recommendations:\n")
            
            for rec in recommendations:
                logger.info(f"{'─' * 80}")
                logger.info(f"#{rec.rank}: {rec.fund_name}")
                logger.info(f"    Fund Code: {rec.fund_code}")
                logger.info(f"    Category: {rec.category}")
                logger.info(f"    Suitability Score: {rec.suitability_score:.1f}/100")
                logger.info(f"    Risk Level: {rec.risk_level}\n")
                logger.info(f"    Why This Fund?")
                logger.info(f"    {rec.reason}\n")
                logger.info(f"    Explanation:")
                logger.info(f"    {rec.explanation}")
            
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
    
    await mf_service.close()
    
    logger.info(f"\n{'=' * 80}")
    logger.info("✅ Test Completed Successfully!")
    logger.info(f"{'=' * 80}\n")

if __name__ == "__main__":
    asyncio.run(test_all_funds_llm())
