"""Services for mutual fund operations"""

import logging
from typing import List, Optional, Dict, Any
import os
from dotenv import load_dotenv
import httpx

load_dotenv()

logger = logging.getLogger(__name__)


class MutualFundService:
    """Service to fetch mutual fund data from MFAPI"""
    
    BASE_URL = os.getenv("MFAPI_BASE_URL", "https://api.mfapi.in")
    TIMEOUT = int(os.getenv("MFAPI_TIMEOUT", 30))
    
    # Categories mapping
    CATEGORIES = {
        "equity": "Equity Funds",
        "debt": "Debt Funds",
        "hybrid": "Hybrid Funds",
        "liquid": "Liquid Funds",
        "money-market": "Money Market Funds",
        "gilt": "Gilt Funds",
        "balanced": "Balanced Funds"
    }
    
    def __init__(self):
        """Initialize the service"""
        self.client = None
        
    async def _get_client(self):
        """Get or create httpx async client"""
        if self.client is None:
            self.client = httpx.AsyncClient(timeout=self.TIMEOUT, verify=False, follow_redirects=True)
        return self.client
    
    async def close(self):
        """Close the client"""
        if self.client:
            await self.client.aclose()
    
    async def get_mutual_funds(self, category: Optional[str] = None, limit: int = 10) -> List[Dict]:
        """Fetch list of mutual funds"""
        try:
            client = await self._get_client()
            
            # MFAPI endpoint to get all funds - returns array
            url = f"{self.BASE_URL}/mf"
            
            response = await client.get(url)
            
            if response.status_code == 200:
                data = response.json()
                funds = []
                
                # MFAPI returns a list of funds with schemeCode, schemeName, etc.
                if isinstance(data, list):
                    logger.info(f"MFAPI returned {len(data)} total funds")
                    
                    for fund_data in data:
                        fund = {
                            "code": fund_data.get('schemeCode', 'N/A'),
                            "name": fund_data.get('schemeName', 'N/A'),
                            "category": self._extract_category(fund_data.get('schemeName', '')),
                            "isin_growth": fund_data.get('isinGrowth'),
                            "isin_div": fund_data.get('isinDivReinvestment')
                        }
                        
                        # If no category filter, add all funds; otherwise filter by category
                        if category is None:
                            funds.append(fund)
                        elif fund.get('category', '').lower() == category.lower():
                            funds.append(fund)
                        
                        if len(funds) >= limit:
                            break
                
                # Log what we got
                categories_found = {}
                for f in funds:
                    cat = f.get('category', 'Unknown')
                    categories_found[cat] = categories_found.get(cat, 0) + 1
                logger.info(f"Fetched {len(funds)} funds. Categories: {categories_found}")
                
                return funds[:limit]
            else:
                logger.error(f"Error fetching funds: {response.status_code}")
                return []
                
        except Exception as e:
            logger.error(f"Error in get_mutual_funds: {str(e)}")
            return []
    
    def _extract_category(self, scheme_name: str) -> str:
        """Extract category from scheme name"""
        name_lower = scheme_name.lower()
        
        if 'liquid' in name_lower or 'money market' in name_lower:
            return 'Liquid'
        elif 'gilt' in name_lower or 'government' in name_lower:
            return 'Gilt'
        elif 'hybrid' in name_lower or 'balanced' in name_lower or 'monthly income' in name_lower:
            return 'Hybrid'
        elif 'debt' in name_lower or 'income' in name_lower or 'bond' in name_lower or 'fixed' in name_lower:
            return 'Debt'
        else:
            return 'Equity'  # Default to equity if category unclear
    
    async def get_fund_details(self, fund_code: str) -> Dict:
        """Get detailed information about a specific fund"""
        try:
            session = await self._get_session()
            
            # MFAPI endpoint for specific fund details
            url = f"{self.BASE_URL}/mf/{fund_code}"
            
            async with session.get(url, timeout=self.TIMEOUT) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    logger.warning(f"Could not fetch fund details for {fund_code}: {response.status}")
                    return {}
                    
        except Exception as e:
            logger.warning(f"Error in get_fund_details: {str(e)}")
            return {}
    
    async def get_categories(self) -> Dict[str, str]:
        """Get available fund categories"""
        return self.CATEGORIES
    
    async def search_funds(self, query: str) -> List[Dict]:
        """Search for funds based on name or category"""
        try:
            all_funds = await self.get_mutual_funds(limit=1000)
            
            query_lower = query.lower()
            results = [
                fund for fund in all_funds
                if query_lower in fund.get('name', '').lower() or 
                   query_lower in fund.get('category', '').lower()
            ]
            
            return results[:10]
            
        except Exception as e:
            logger.error(f"Error in search_funds: {str(e)}")
            return []
    
    async def get_funds_by_category(self, category: str) -> List[Dict]:
        """Get all funds in a specific category"""
        return await self.get_mutual_funds(category=category, limit=50)
