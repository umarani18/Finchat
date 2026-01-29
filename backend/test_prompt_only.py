#!/usr/bin/env python3
"""
Simple test - USER PROMPT ONLY!
"""

import asyncio
import logging
from dotenv import load_dotenv
from agents.mf_agent import MutualFundAgent
from services.mf_service import MutualFundService
from utils.logger import setup_logger

logger = setup_logger(__name__)
load_dotenv()

async def test_prompt_only():
    """Test with ONLY user prompt"""
    
    print("\n" + "="*80)
    print("🚀 SIMPLIFIED: User Prompt Only → Fetch ALL Funds → Get Suggestions")
    print("="*80 + "\n")
    
    mf_service = MutualFundService()
    mf_agent = MutualFundAgent(mf_service)
    
    prompts = [
        "I want to invest ₹5 lakh for my child's education in 10 years",
        "Looking for safe options for emergency fund, conservative investor",
        "Aggressive growth strategy, I'm young and have 30 year horizon"
    ]
    
    for i, prompt in enumerate(prompts, 1):
        print(f"\n{'='*80}")
        print(f"TEST {i}: User says: \"{prompt}\"")
        print(f"{'='*80}\n")
        
        try:
            # ONLY pass the prompt - that's it!
            recommendations = await mf_agent.get_recommendations(prompt)
            
            print(f"\n✅ Got {len(recommendations)} Recommendations:\n")
            
            for rec in recommendations:
                print(f"{'-'*80}")
                print(f"#{rec.rank}: {rec.fund_name}")
                print(f"    Code: {rec.fund_code} | Category: {rec.category} | Score: {rec.suitability_score:.0f}/100")
                print(f"\n    💡 Why: {rec.reason}\n")
                print(f"    📖 Details: {rec.explanation}")
                
        except Exception as e:
            logger.error(f"❌ Error: {e}")
            import traceback
            logger.error(traceback.format_exc())
    
    await mf_service.close()
    
    print(f"\n{'='*80}")
    print("✅ All Tests Completed!")
    print(f"{'='*80}\n")

if __name__ == "__main__":
    asyncio.run(test_prompt_only())
