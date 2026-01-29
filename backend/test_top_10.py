#!/usr/bin/env python3
"""
Test top 10 recommendations from backend
"""

import asyncio
from dotenv import load_dotenv
from agents.mf_agent import MutualFundAgent
from services.mf_service import MutualFundService
from utils.logger import setup_logger

logger = setup_logger(__name__)
load_dotenv()

async def test_top_10():
    """Test getting top 10 recommendations"""
    
    print("\n" + "="*80)
    print("🚀 TESTING: Top 10 Mutual Fund Recommendations")
    print("="*80 + "\n")
    
    mf_service = MutualFundService()
    mf_agent = MutualFundAgent(mf_service)
    
    prompt = "I want to invest ₹5 lakhs for long-term growth with moderate risk over 20 years"
    
    print(f"Prompt: {prompt}\n")
    print("Fetching top 10 recommendations...")
    
    try:
        recommendations = await mf_agent.get_recommendations(prompt)
        
        print(f"\n✅ Got {len(recommendations)} recommendations:\n")
        
        for rec in recommendations:
            print(f"{rec.rank}. {rec.fund_name}")
            print(f"   Code: {rec.fund_code} | Category: {rec.category}")
            print(f"   Score: {rec.suitability_score:.0f}/100 | Risk: {rec.risk_level}")
            print(f"   Reason: {rec.reason[:80]}...")
            print()
        
    except Exception as e:
        logger.error(f"Error: {e}")
        import traceback
        logger.error(traceback.format_exc())
    
    await mf_service.close()
    
    print("="*80)
    print("✅ Test Complete!")
    print("="*80 + "\n")

if __name__ == "__main__":
    asyncio.run(test_top_10())
