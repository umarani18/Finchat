"""
Example queries and expected responses for the Mutual Fund Suggestion System
"""

# Example 1: Conservative Investor
QUERY_1 = """
I'm 60 years old and nearing retirement. I have 100,000 rupees that I want to 
invest safely for the next 5 years. I need stable income and cannot afford to 
lose money. I prefer government-backed and low-risk investments.
"""

EXPECTED_RESPONSE_1 = {
    "count": 3,
    "recommendations": [
        {
            "rank": 1,
            "fund_name": "Liquid Fund / Gilt Fund",
            "category": "Gilt",
            "risk_level": "low",
            "suitability_score": 90,
            "explanation": "Government-backed securities with minimal risk"
        },
        {
            "rank": 2,
            "fund_name": "Short Duration Debt Fund",
            "category": "Debt",
            "risk_level": "low",
            "suitability_score": 85
        },
        {
            "rank": 3,
            "fund_name": "Banking & PSU Fund",
            "category": "Debt",
            "risk_level": "low",
            "suitability_score": 80
        }
    ]
}

# Example 2: Aggressive Investor
QUERY_2 = """
I'm 25 years old with a 30-year investment horizon until retirement. I want to 
maximize my wealth through capital appreciation. I can tolerate market volatility. 
I have 200,000 rupees to invest. I prefer growth-oriented investments.
"""

EXPECTED_RESPONSE_2 = {
    "count": 3,
    "recommendations": [
        {
            "rank": 1,
            "fund_name": "Large Cap Growth Fund",
            "category": "Equity",
            "risk_level": "high",
            "suitability_score": 88
        },
        {
            "rank": 2,
            "fund_name": "Mid Cap Fund",
            "category": "Equity",
            "risk_level": "high",
            "suitability_score": 85
        },
        {
            "rank": 3,
            "fund_name": "Diversified Equity Fund",
            "category": "Equity",
            "risk_level": "high",
            "suitability_score": 82
        }
    ]
}

# Example 3: Balanced Investor
QUERY_3 = """
I'm 35 years old with 10 years until my child's education expenses. I have 
75,000 rupees to invest and need a balance between growth and stability. 
Moderate risk is acceptable. I want both capital appreciation and safety.
"""

EXPECTED_RESPONSE_3 = {
    "count": 3,
    "recommendations": [
        {
            "rank": 1,
            "fund_name": "Balanced Advantage Fund",
            "category": "Hybrid",
            "risk_level": "medium",
            "suitability_score": 87
        },
        {
            "rank": 2,
            "fund_name": "Multi-Asset Fund",
            "category": "Hybrid",
            "risk_level": "medium",
            "suitability_score": 84
        },
        {
            "rank": 3,
            "fund_name": "Debt Fund",
            "category": "Debt",
            "risk_level": "low",
            "suitability_score": 80
        }
    ]
}

# Example 4: Emergency Fund
QUERY_4 = """
I need an emergency fund for 6 months of expenses. I have 50,000 rupees and 
need quick access to money if needed. Safety and liquidity are most important.
"""

EXPECTED_RESPONSE_4 = {
    "count": 3,
    "recommendations": [
        {
            "rank": 1,
            "fund_name": "Liquid Fund",
            "category": "Liquid",
            "risk_level": "low",
            "suitability_score": 95
        },
        {
            "rank": 2,
            "fund_name": "Money Market Fund",
            "category": "Liquid",
            "risk_level": "low",
            "suitability_score": 92
        },
        {
            "rank": 3,
            "fund_name": "Savings Fund",
            "category": "Liquid",
            "risk_level": "low",
            "suitability_score": 88
        }
    ]
}

# Example 5: Tax Planning
QUERY_5 = """
I have 50,000 rupees to invest and want to save taxes. I'm in a high tax bracket. 
I have a 5-year time horizon and moderate risk tolerance. I'm interested in tax-
efficient investments.
"""

EXPECTED_RESPONSE_5 = {
    "count": 3,
    "recommendations": [
        {
            "rank": 1,
            "fund_name": "ELSS Fund",
            "category": "Equity",
            "risk_level": "medium",
            "suitability_score": 90,
            "explanation": "Provides Section 80C tax deduction with growth potential"
        },
        {
            "rank": 2,
            "fund_name": "Equity Dividend Fund",
            "category": "Equity",
            "risk_level": "medium",
            "suitability_score": 85
        },
        {
            "rank": 3,
            "fund_name": "Growth Fund",
            "category": "Equity",
            "risk_level": "medium",
            "suitability_score": 82
        }
    ]
}

# Testing Instructions
"""
To test these examples:

1. Start the system:
   Terminal 1: cd backend && python main.py
   Terminal 2: cd frontend && npm run dev

2. Open http://localhost:3000

3. Copy and paste each QUERY into the search box

4. Verify that you get 3+ recommendations

5. Check that recommendations match the risk profile

6. Verify educational explanations are provided

Expected Results:
- All queries return exactly 3 recommendations
- Recommendations match user risk profile
- Each recommendation has detailed explanation
- Risk levels are correctly assigned
- Suitability scores are reasonable
- All API responses have status: "success"

Success Criteria:
✓ 3+ recommendations returned
✓ Recommendations are relevant
✓ Explanations are educational
✓ No errors in responses
✓ Frontend displays beautifully
✓ Risk levels are appropriate
"""
