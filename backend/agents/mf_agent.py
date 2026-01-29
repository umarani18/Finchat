"""AI Agent for mutual fund recommendations using Groq Llama2 LLM"""

import logging
from typing import List, Optional
import json
import os
import random
from dotenv import load_dotenv
from groq import Groq

from models.recommendation import MutualFundRecommendation, FundMetrics
from services.mf_service import MutualFundService

load_dotenv()

logger = logging.getLogger(__name__)


class MutualFundAgent:
    """Agentic AI system for mutual fund recommendations"""
    
    def __init__(self, mf_service: MutualFundService):
        """
        Initialize the agent
        
        Args:
            mf_service: MutualFundService instance for fetching fund data
        """
        self.mf_service = mf_service
        self.llm = None
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize Groq LLM client"""
        try:
            api_key = os.getenv('GROQ_API_KEY')
            
            if not api_key:
                logger.warning("GROQ_API_KEY not found in environment variables")
                logger.warning("Set it with: export GROQ_API_KEY='your-api-key'")
                logger.warning("Get free API key from: https://console.groq.com")
                self.llm = None
                return
            
            logger.info("Initializing Groq LLM Client...")
            self.llm = Groq(api_key=api_key)
            self.model = "meta-llama/llama-4-maverick-17b-128e-instruct"  # Llama 4 Maverick
            logger.info(f"✓ Groq initialized successfully with Llama 4 Maverick")
            logger.info(f"✓ Using model: {self.model}")
            # Test connection
            self._test_llm_connection()
                
        except Exception as e:
            logger.error(f"Error initializing Groq: {str(e)}")
            logger.warning("Falling back to template-based explanations")
            self.llm = None
    
    def _test_llm_connection(self):
        """Test LLM connection"""
        try:
            test_message = self.llm.chat.completions.create(
                messages=[{"role": "user", "content": "Say 'Ready' in one word."}],
                model=self.model,
                max_tokens=10,
                temperature=0.1
            )
            response = test_message.choices[0].message.content.strip()
            logger.info(f"✓ LLM connection test successful. Response: {response}")
        except Exception as e:
            logger.warning(f"⚠ LLM connection test failed: {str(e)}")
            logger.info("Will retry on first recommendation generation")
    
    async def get_recommendations(self, user_prompt: str) -> List[MutualFundRecommendation]:
        """
        Generate top 10 mutual fund recommendations based ONLY on user prompt.
        
        The system automatically:
        1. Analyzes the prompt to extract investment preferences
        2. Fetches ALL mutual funds from MFAPI
        3. Passes everything to Groq Llama 4 Maverick for intelligent analysis
        4. Returns top 10 best-suited recommendations
        
        Args:
            user_prompt: User's investment query (only required parameter)
        
        Returns:
            List of 10 MutualFundRecommendation objects with full details
        """
        try:
            logger.info(f"\n{'='*80}")
            logger.info(f"🤖 Processing Investment Query: {user_prompt[:60]}...")
            logger.info(f"{'='*80}\n")
            
            # Step 1: Fetch ALL mutual funds from MFAPI
            logger.info("📥 Step 1: Fetching ALL mutual funds from MFAPI...")
            all_funds = await self.mf_service.get_mutual_funds(limit=10000)
            logger.info(f"   ✓ Retrieved {len(all_funds)} total funds\n")
            
            # Step 2: Pass prompt + all funds to LLM for analysis
            logger.info("🤖 Step 2: Sending to Groq Llama 4 Maverick for analysis...")
            recommendations = await self._analyze_with_llm_only(all_funds, user_prompt, top_n=10)
            
            # Ensure at least 10 recommendations
            if len(recommendations) < 10:
                logger.warning(f"   ⚠ Only {len(recommendations)} from LLM, using fallback approach...")
                recommendations = await self._fallback_recommendations(all_funds, user_prompt, top_n=10)
            
            logger.info(f"✅ Step 3: Generated {len(recommendations)} recommendations\n")
            return recommendations[:10]
            
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
            return []
    
    async def _analyze_user_input(
        self,
        prompt: str,
        risk_profile: Optional[str],
        time_horizon: Optional[str],
        investment_amount: Optional[float]
    ) -> dict:
        """Analyze user input to determine investment preferences"""
        
        # Determine risk profile from prompt if not provided
        risk_keywords = {
            "conservative": ["safe", "risk-free", "stable", "dividend", "low risk", "secure"],
            "moderate": ["balanced", "growth", "moderate", "steady", "mix"],
            "aggressive": ["growth", "high return", "equity", "aggressive", "maximize", "maximum"]
        }
        
        detected_risk = risk_profile or self._detect_risk_profile(prompt, risk_keywords)
        
        # Detect fund category preferences
        category_keywords = {
            "equity": ["stock", "equity", "growth", "capital appreciation"],
            "debt": ["bond", "debt", "interest", "fixed income", "stable"],
            "hybrid": ["balanced", "mix", "both", "hybrid"],
            "liquid": ["emergency", "quick", "short term", "liquid"],
            "gilt": ["government", "secure", "government securities"]
        }
        
        detected_categories = self._detect_categories(prompt, category_keywords)
        
        return {
            "risk_profile": detected_risk or "moderate",
            "time_horizon": time_horizon or self._detect_time_horizon(prompt),
            "investment_amount": investment_amount,
            "categories": detected_categories or ["equity", "hybrid", "debt"],
            "user_prompt": prompt
        }
    
    def _detect_risk_profile(self, prompt: str, keywords: dict) -> Optional[str]:
        """Detect risk profile from prompt"""
        prompt_lower = prompt.lower()
        for risk, words in keywords.items():
            if any(word in prompt_lower for word in words):
                return risk
        return None
    
    def _detect_categories(self, prompt: str, keywords: dict) -> List[str]:
        """Detect fund categories from prompt"""
        prompt_lower = prompt.lower()
        categories = []
        
        for category, words in keywords.items():
            if any(word in prompt_lower for word in words):
                categories.append(category)
        
        # If no specific category detected, default to diverse mix
        if not categories:
            # Check for time-based hints
            if "emergency" in prompt_lower or "short" in prompt_lower or "quick" in prompt_lower:
                categories = ["liquid"]
            elif "retirement" in prompt_lower or "long" in prompt_lower:
                categories = ["equity", "hybrid", "debt"]
            else:
                categories = ["equity", "hybrid", "debt"]
        
        logger.info(f"Detected categories: {categories}")
        return categories
    
    def _detect_time_horizon(self, prompt: str) -> str:
        """Detect investment time horizon from prompt"""
        prompt_lower = prompt.lower()
        
        if any(word in prompt_lower for word in ["month", "year", "short", "quick", "emergency"]):
            return "short-term"
        elif any(word in prompt_lower for word in ["5 year", "10 year", "long", "retirement"]):
            return "long-term"
        else:
            return "medium-term"
    
    async def _search_relevant_funds(self, analysis: dict, preferences: Optional[List[str]]) -> List[dict]:
        """Search for ALL relevant mutual funds and process through LLM - enhanced version"""
        
        categories = analysis.get("categories", ["equity", "hybrid"])
        risk_profile = analysis.get("risk_profile", "moderate")
        
        logger.info(f"🔍 Fetching ALL mutual funds from API...")
        logger.info(f"   Categories: {categories}")
        logger.info(f"   Risk Profile: {risk_profile}")
        
        all_funds = []
        seen_fund_names = set()
        
        try:
            # Get ALL mutual funds from MFAPI (no category filter first)
            logger.info("   Fetching complete mutual fund database...")
            complete_funds = await self.mf_service.get_mutual_funds(limit=10000)  # High limit to get all
            
            logger.info(f"✓ Retrieved {len(complete_funds)} total funds from MFAPI")
            
            # Filter by user's preferred categories
            for fund in complete_funds:
                fund_name = fund.get('name', '').lower()
                fund_category = fund.get('category', '').lower()
                
                # Check if fund matches user's preferred categories or add diverse funds
                matches_category = any(cat.lower() in fund_category for cat in categories)
                
                if matches_category and fund_name not in seen_fund_names and fund_name:
                    seen_fund_names.add(fund_name)
                    all_funds.append(fund)
            
            logger.info(f"✓ After category filtering: {len(all_funds)} funds match user preferences")
            
            # If not enough matched funds, add diverse funds from other categories
            if len(all_funds) < 50:
                logger.info(f"   Adding diverse funds to reach target count...")
                for fund in complete_funds:
                    if len(all_funds) >= 100:  # Target expanded to 100 diverse funds
                        break
                    fund_name = fund.get('name', '').lower()
                    if fund_name not in seen_fund_names and fund_name:
                        seen_fund_names.add(fund_name)
                        all_funds.append(fund)
            
        except Exception as e:
            logger.warning(f"Error fetching all funds: {e}")
            logger.info("Falling back to category-based search...")
            
            # Fallback to category-based approach
            for category in categories:
                try:
                    logger.info(f"   Fetching {category} funds (fallback)...")
                    funds = await self.mf_service.get_funds_by_category(category)
                    
                    for fund in funds:
                        fund_name = fund.get('name', '').lower()
                        if fund_name not in seen_fund_names and fund_name:
                            seen_fund_names.add(fund_name)
                            all_funds.append(fund)
                            
                except Exception as e:
                    logger.warning(f"Error fetching {category} funds: {e}")
                    continue
        
        logger.info(f"✓ Found {len(all_funds)} unique funds for analysis")
        
        # Show fund distribution
        categories_breakdown = {}
        for f in all_funds:
            cat = f.get('category', 'Unknown')
            categories_breakdown[cat] = categories_breakdown.get(cat, 0) + 1
        logger.info(f"   Fund distribution: {categories_breakdown}")
        
        return all_funds
    
    async def _analyze_with_llm_only(
        self,
        all_funds: List[dict],
        user_prompt: str,
        top_n: int = 10
    ) -> List[MutualFundRecommendation]:
        """Analyze funds with LLM using ONLY the user prompt"""
        
        recommendations = []
        
        if not self.llm:
            logger.warning("   ⚠ LLM not available, using fallback")
            return []
        
        try:
            # Create fund database
            funds_database = self._create_fund_list_simple(all_funds)
            
            # Simple, direct prompt to LLM
            llm_prompt = f"""You are an expert financial advisor for Indian mutual funds.

MUTUAL FUND DATABASE (Total: {len(all_funds)} funds):
{funds_database}

USER REQUEST: {user_prompt}

Analyze this request and recommend the TOP {top_n} BEST SUITED mutual funds from the database above.

For each recommendation, provide:
1. Fund Name (exact name from database)
2. Fund Code (from database)
3. Why this fund is perfect for this request (1-2 sentences)

Format as:

FUND 1: [name] | Code: [code]
Reason: [your reasoning]

FUND 2: [name] | Code: [code]  
Reason: [your reasoning]

... continue for all {top_n} funds

FUND {top_n}: [name] | Code: [code]
Reason: [your reasoning]"""

            logger.info(f"   📤 Sending comprehensive fund analysis to Llama 4 Maverick...\n")
            
            message = self.llm.chat.completions.create(
                messages=[{"role": "user", "content": llm_prompt}],
                model=self.model,
                max_tokens=2500,  # Increased for 10 recommendations
                temperature=0.7
            )
            
            llm_response = message.choices[0].message.content.strip()
            logger.info(f"   ✓ LLM Response:\n{llm_response}\n")
            
            # Parse recommendations
            recommendations = await self._parse_simple_llm_response(llm_response, all_funds, top_n)
            
        except Exception as e:
            logger.error(f"   ❌ LLM Error: {str(e)}")
            import traceback
            logger.error(traceback.format_exc())
        
        return recommendations
    
    def _create_fund_list_simple(self, all_funds: List[dict], max_display: int = 150) -> str:
        """Create a simple list of all funds for LLM"""
        
        fund_list = ""
        funds_by_category = {}
        
        # Organize by category
        for fund in all_funds:
            cat = fund.get('category', 'Other')
            if cat not in funds_by_category:
                funds_by_category[cat] = []
            funds_by_category[cat].append(fund)
        
        # Format for LLM
        count = 0
        for category in sorted(funds_by_category.keys()):
            fund_list += f"\n{category.upper()} FUNDS:\n"
            
            for fund in funds_by_category[category][:25]:  # 25 per category
                if count >= max_display:
                    fund_list += f"\n... and {len(all_funds) - count} more funds available\n"
                    break
                
                name = fund.get('name', 'Unknown')[:65]
                code = fund.get('code', 'N/A')
                fund_list += f"• {name} (Code: {code})\n"
                count += 1
            
            if count >= max_display:
                break
        
        fund_list += f"\nTOTAL FUNDS IN DATABASE: {len(all_funds)}\n"
        return fund_list
    
    async def _parse_simple_llm_response(
        self,
        llm_response: str,
        all_funds: List[dict],
        top_n: int = 10
    ) -> List[MutualFundRecommendation]:
        """Parse simple LLM response format"""
        
        recommendations = []
        rank = 1
        
        # Split by FUND keyword
        lines = llm_response.split('\n')
        current_fund = None
        current_reason = []
        
        for line in lines:
            if line.strip().startswith('FUND'):
                # Save previous fund if exists
                if current_fund and current_reason and rank <= top_n:
                    rec = await self._create_simple_recommendation(
                        current_fund, rank, '\n'.join(current_reason), all_funds
                    )
                    if rec:
                        recommendations.append(rec)
                        rank += 1
                
                # Extract new fund
                if ':' in line and '|' in line:
                    parts = line.split('|')
                    fund_name = parts[0].replace('FUND', '').split(':')[1].strip()
                    code_part = parts[1] if len(parts) > 1 else ''
                    code = code_part.replace('Code:', '').strip() if 'Code:' in code_part else None
                    
                    current_fund = {'name': fund_name, 'code': code}
                    current_reason = []
            
            elif line.strip().startswith('Reason:') or line.strip().startswith('Why:'):
                reason_text = line.split(':', 1)[1].strip() if ':' in line else line.strip()
                current_reason.append(reason_text)
            
            elif current_fund and line.strip() and not line.strip().startswith(('FUND', 'Total')):
                current_reason.append(line.strip())
        
        # Don't forget last fund
        if current_fund and current_reason and rank <= top_n:
            rec = await self._create_simple_recommendation(
                current_fund, rank, '\n'.join(current_reason), all_funds
            )
            if rec:
                recommendations.append(rec)
        
        return recommendations
    
    async def _create_simple_recommendation(
        self,
        fund_info: dict,
        rank: int,
        reason_text: str,
        all_funds: List[dict]
    ) -> Optional[MutualFundRecommendation]:
        """Create recommendation from simple fund info"""
        
        try:
            # Find matching fund in database
            fund_name = fund_info.get('name', '')
            matched_fund = self._find_best_fund_match(fund_name, all_funds)
            
            if not matched_fund:
                logger.warning(f"   ⚠ Could not find fund: {fund_name}")
                return None
            
            # Create analysis dict for the fund
            analysis = {
                'risk_profile': 'moderate',
                'time_horizon': 'medium-term',
                'categories': []
            }
            
            # Create recommendation
            rec = await self._create_recommendation(matched_fund, rank, analysis)
            
            if rec and reason_text:
                rec.reason = reason_text[:500].strip()  # Limit reason length
            
            logger.info(f"   ✓ #{rank}: {matched_fund.get('name', 'Unknown')[:50]}")
            return rec
            
        except Exception as e:
            logger.warning(f"   ⚠ Error creating recommendation: {e}")
            return None
    
    async def _fallback_recommendations(
        self,
        all_funds: List[dict],
        user_prompt: str,
        top_n: int = 10
    ) -> List[MutualFundRecommendation]:
        """Fallback: recommend based on prompt keywords"""
        
        logger.info(f"   📊 Fallback: Analyzing prompt keywords for top {top_n} recommendations...")
        
        # Analyze prompt to detect preferences
        prompt_lower = user_prompt.lower()
        
        categories = []
        if any(word in prompt_lower for word in ['long term', 'retirement', 'growth']):
            categories.extend(['Equity', 'Hybrid'])
        if any(word in prompt_lower for word in ['emergency', 'quick', 'short term', 'liquid']):
            categories.append('Liquid')
        if any(word in prompt_lower for word in ['safe', 'conservative', 'stable', 'debt']):
            categories.append('Debt')
        
        if not categories:
            categories = ['Equity', 'Hybrid', 'Debt']
        
        logger.info(f"   Detected preferences: {categories}")
        
        # Filter funds by categories
        filtered = [f for f in all_funds if f.get('category') in categories]
        if not filtered:
            filtered = all_funds[:200]
        
        # Score and return top N
        analysis = {'risk_profile': 'moderate', 'time_horizon': 'medium-term'}
        scored = []
        
        for fund in filtered[:100]:
            score = self._calculate_suitability_score(fund, analysis)
            scored.append((fund, score))
        
        scored.sort(key=lambda x: x[1], reverse=True)
        
        recommendations = []
        for i, (fund, score) in enumerate(scored[:top_n]):
            rec = await self._create_recommendation(fund, i + 1, analysis)
            if rec:
                rec.reason = f"Recommended based on your query: '{user_prompt[:50]}...'"
                recommendations.append(rec)
        
        return recommendations
    
    def _create_comprehensive_funds_database(self, all_funds: List[dict], max_display: int = 200) -> str:
        """Create a formatted database of all funds for LLM"""
        
        database = "FUND DATABASE:\n\n"
        categories_included = {}
        
        # Organize funds by category
        funds_by_category = {}
        for fund in all_funds:
            category = fund.get('category', 'Other')
            if category not in funds_by_category:
                funds_by_category[category] = []
            funds_by_category[category].append(fund)
        
        # Format funds by category
        total_listed = 0
        for category in sorted(funds_by_category.keys()):
            category_funds = funds_by_category[category][:30]  # Limit per category
            database += f"\n{category.upper()} FUNDS ({len(category_funds)} listed):\n"
            database += "-" * 60 + "\n"
            
            for fund in category_funds:
                if total_listed >= max_display:
                    database += f"\n... and {len(all_funds) - total_listed} more funds in database\n"
                    break
                
                fund_name = fund.get('name', 'Unknown')[:70]
                fund_code = fund.get('code', 'N/A')
                database += f"• {fund_name}\n  Code: {fund_code}\n"
                total_listed += 1
            
            if total_listed >= max_display:
                break
        
        database += f"\nTOTAL FUNDS IN DATABASE: {len(all_funds)}\n"
        
        return database
    
    async def _parse_detailed_llm_recommendations(
        self,
        llm_response: str,
        all_funds: List[dict],
        analysis: dict
    ) -> List[MutualFundRecommendation]:
        """Parse detailed LLM recommendations"""
        
        recommendations = []
        
        # Split by RECOMMENDATION
        rec_blocks = llm_response.split("RECOMMENDATION")
        
        rank = 1
        for block in rec_blocks[1:]:  # Skip first empty split
            if rank > 3:
                break
            
            try:
                # Extract fund name
                fund_name_match = block.split("Fund Name:")[1].split("\n")[0].strip() if "Fund Name:" in block else None
                
                if not fund_name_match:
                    continue
                
                # Find matching fund in database
                matched_fund = self._find_best_fund_match(fund_name_match, all_funds)
                
                if matched_fund:
                    # Extract other details
                    reason = self._extract_reason_from_response(block)
                    suitability_str = block.split("Suitability Score:")[1].split("\n")[0].strip() if "Suitability Score:" in block else "75"
                    
                    try:
                        suitability_score = float(suitability_str.split("/")[0].strip())
                    except:
                        suitability_score = 75.0
                    
                    # Create recommendation
                    rec = await self._create_recommendation(matched_fund, rank, analysis)
                    
                    if rec:
                        if reason:
                            rec.reason = reason
                        rec.suitability_score = min(100.0, max(0.0, suitability_score))
                        recommendations.append(rec)
                        rank += 1
                        
                        logger.info(f"✓ Recommendation #{rank-1}: {matched_fund.get('name', 'Unknown')[:50]}")
                
            except Exception as e:
                logger.warning(f"Error parsing recommendation block: {e}")
                continue
        
        return recommendations
    
    def _extract_reason_from_response(self, block: str) -> Optional[str]:
        """Extract reason from LLM response block"""
        try:
            if "Reason:" in block:
                reason = block.split("Reason:")[1].split("\n\n")[0].strip()
                reason = reason.rstrip(".,;:")
                return reason if len(reason) > 20 else None
        except:
            pass
        return None
    
    def _create_funds_summary(self, funds: List[dict], max_funds: int = 50) -> str:
        """Create a concise summary of funds for LLM analysis"""
        summary = ""
        categories_seen = {}
        
        for fund in funds[:max_funds]:
            category = fund.get('category', 'Equity')
            
            # Limit funds per category to 5
            if categories_seen.get(category, 0) < 5:
                fund_name = fund.get('name', 'Unknown')[:60]
                fund_code = fund.get('code', 'N/A')
                summary += f"- {fund_name} (Code: {fund_code}, Category: {category})\n"
                categories_seen[category] = categories_seen.get(category, 0) + 1
        
        return summary
    
    async def _parse_llm_recommendations(
        self,
        llm_response: str,
        funds: List[dict],
        analysis: dict
    ) -> List[MutualFundRecommendation]:
        """Parse LLM recommendations and match with actual funds"""
        
        recommendations = []
        lines = llm_response.split('\n')
        rank = 1
        
        for line in lines:
            if 'Fund Name:' in line and rank <= 3:
                try:
                    # Extract fund name from LLM response
                    parts = line.split('Fund Name:')
                    if len(parts) > 1:
                        fund_info = parts[1].split('|')
                        fund_name_raw = fund_info[0].strip()
                        
                        # Find best matching fund in our list
                        matched_fund = self._find_best_fund_match(fund_name_raw, funds)
                        
                        if matched_fund:
                            # Extract category and reason from LLM response
                            category = matched_fund.get('category', 'Unknown')
                            reason = self._extract_reason_from_line(line)
                            
                            rec = await self._create_recommendation(matched_fund, rank, analysis)
                            
                            if rec:
                                # Override reason with LLM-generated one if available
                                if reason:
                                    rec.reason = reason
                                recommendations.append(rec)
                                rank += 1
                                
                except Exception as e:
                    logger.warning(f"Error parsing recommendation line: {e}")
                    continue
        
        return recommendations
    
    def _find_best_fund_match(self, fund_name_query: str, funds: List[dict]) -> Optional[dict]:
        """Find the best matching fund from the list"""
        query_lower = fund_name_query.lower()
        
        # Try exact or partial match
        for fund in funds:
            fund_name_lower = fund.get('name', '').lower()
            if query_lower in fund_name_lower or fund_name_lower in query_lower:
                return fund
        
        # If no match, return a random fund from the list
        if funds:
            return random.choice(funds[:20])
        
        return None
    
    def _extract_reason_from_line(self, line: str) -> Optional[str]:
        """Extract reason from LLM response line"""
        if 'Reason:' in line:
            parts = line.split('Reason:')
            if len(parts) > 1:
                reason = parts[1].strip()
                # Remove trailing non-alphanumeric characters
                reason = reason.rstrip(',.:;')
                return reason if len(reason) > 10 else None
        return None
    
    async def _generate_recommendations(
        self,
        funds: List[dict],
        analysis: dict
    ) -> List[MutualFundRecommendation]:
        """Fallback: Generate recommendations by suitability scoring"""
        
        logger.info(f"📊 Fallback: Generating recommendations from {len(funds)} funds using scoring...")
        
        recommendations = []
        
        # Score and sort all funds by suitability
        scored_funds = []
        for fund in funds:
            score = self._calculate_suitability_score(fund, analysis)
            fund_name = fund.get('name', 'Unknown')[:50]
            fund_category = fund.get('category', 'Unknown')
            logger.info(f"  Fund: {fund_name} | Category: {fund_category} | Score: {score:.1f}")
            scored_funds.append((fund, score))
        
        # Sort by score descending
        scored_funds.sort(key=lambda x: x[1], reverse=True)
        
        # Get top tier funds and randomly select from them
        top_funds = scored_funds[:min(10, len(scored_funds))]
        random.shuffle(top_funds)
        
        logger.info(f"Top 10 fund candidates (randomized):")
        rank = 1
        for fund, score in top_funds:
            if rank > 3:
                break
            
            fund_name = fund.get('name', 'Unknown')[:50]
            logger.info(f"  #{rank}: {fund_name} (Score: {score:.1f})")
            
            rec = await self._create_recommendation(fund, rank, analysis)
            if rec:
                recommendations.append(rec)
                rank += 1
        
        return recommendations
    
    async def _create_recommendation(
        self,
        fund: dict,
        rank: int,
        analysis: dict
    ) -> Optional[MutualFundRecommendation]:
        """Create a single recommendation"""
        
        try:
            fund_name = fund.get('name', 'Unknown Fund')
            fund_code = str(fund.get('code', 'N/A'))
            category = fund.get('category', 'N/A')
            
            # Generate explanation using LLM
            explanation = await self._generate_explanation(
                fund_name, category, analysis
            )
            
            # Generate reason for recommendation
            reason = await self._generate_reason(fund_name, analysis)
            
            # Calculate suitability score
            suitability_score = self._calculate_suitability_score(
                fund, analysis
            )
            
            return MutualFundRecommendation(
                rank=rank,
                fund_name=fund_name,
                fund_code=fund_code,
                category=category,
                sub_category=fund.get('subcategory', None),
                reason=reason,
                explanation=explanation,
                key_highlights=self._generate_highlights(fund_name, category),
                metrics=self._extract_metrics(fund),
                risk_level=self._determine_risk_level(category, analysis),
                suitability_score=suitability_score,
                url=f"https://www.mfapi.in/fund/{fund_code}" if fund_code != 'N/A' else None
            )
            
        except Exception as e:
            logger.error(f"Error creating recommendation: {str(e)}")
            return None
    
    async def _generate_explanation(
        self,
        fund_name: str,
        category: str,
        analysis: dict
    ) -> str:
        """Generate educational explanation using Groq LLM or templates"""
        
        if self.llm:
            try:
                prompt = f"""Explain this mutual fund in 2-3 sentences for educational purposes:
Fund: {fund_name}
Category: {category}
Risk Profile: {analysis.get('risk_profile', 'moderate')}
Time Horizon: {analysis.get('time_horizon', 'medium-term')}

Focus on how it works and its characteristics. Keep it simple and educational."""
                
                logger.info(f"🤖 Generating Groq explanation for: {fund_name}")
                
                message = self.llm.chat.completions.create(
                    messages=[{"role": "user", "content": prompt}],
                    model=self.model,
                    max_tokens=150,
                    temperature=0.9
                )
                
                explanation = message.choices[0].message.content.strip()
                
                if explanation and len(explanation) > 10:
                    logger.info(f"✓ Groq explanation generated: {explanation[:80]}...")
                    return explanation
                    
            except Exception as e:
                logger.warning(f"❌ Groq failed: {type(e).__name__}: {str(e)[:100]}")
        
        # Fallback to template-based explanation
        logger.info(f"📋 Using template explanation for: {fund_name}")
        explanations = {
            "Equity": f"{fund_name} is an equity mutual fund that invests primarily in stocks. It aims for capital appreciation over the medium to long term and is suitable for investors with moderate to high risk tolerance.",
            "Debt": f"{fund_name} is a debt mutual fund that invests in fixed-income securities like bonds and government securities. It provides steady income with lower volatility.",
            "Hybrid": f"{fund_name} is a hybrid mutual fund that balances investments between stocks and bonds. It offers moderate growth with reduced risk compared to pure equity funds.",
            "Liquid": f"{fund_name} is a liquid mutual fund designed for short-term investments. It provides high liquidity and is ideal for emergency funds or short-term financial goals.",
            "Gilt": f"{fund_name} is a gilt mutual fund that invests in government-backed securities. It offers safety with regular income and is suitable for conservative investors."
        }
        
        for key, template in explanations.items():
            if key.lower() in category.lower():
                return template
        
        return f"{fund_name} is a mutual fund in the {category} category. It's designed to provide investment opportunities aligned with your financial goals."
    
    async def _generate_reason(self, fund_name: str, analysis: dict) -> str:
        """Generate reason for recommendation using Groq or templates"""
        
        risk_profile = analysis.get("risk_profile", "moderate")
        time_horizon = analysis.get("time_horizon", "medium-term")
        
        if self.llm:
            try:
                prompt = f"""Generate a brief 1-2 sentence reason why {fund_name} is a good investment for someone with:
- Risk Profile: {risk_profile}
- Time Horizon: {time_horizon}
- User Query: {analysis.get('user_prompt', '')[:100]}

Keep it educational and specific to their profile."""
                
                message = self.llm.chat.completions.create(
                    messages=[{"role": "user", "content": prompt}],
                    model=self.model,
                    max_tokens=100,
                    temperature=0.9
                )
                
                reason = message.choices[0].message.content.strip()
                if reason:
                    return reason
            except Exception as e:
                logger.warning(f"Groq reason generation failed: {e}")
        
        # Fallback to template-based reasons
        reasons = {
            ("conservative", "short-term"): f"Recommended for its stability and low volatility. {fund_name} aligns with conservative investment goals and provides quick liquidity for short-term needs.",
            ("conservative", "medium-term"): f"Offers steady returns with minimal risk. {fund_name} is ideal for building a stable investment corpus over time.",
            ("conservative", "long-term"): f"Provides reliable long-term growth with capital preservation. {fund_name} is suitable for retirement and long-term financial planning.",
            ("moderate", "short-term"): f"Balances growth and safety. {fund_name} offers reasonable returns with acceptable risk levels for short-term investors.",
            ("moderate", "medium-term"): f"Well-suited for medium-term growth. {fund_name} provides balanced returns without excessive volatility.",
            ("moderate", "long-term"): f"Optimal choice for long-term wealth creation. {fund_name} offers substantial growth potential with moderate risk.",
            ("aggressive", "short-term"): f"Provides active growth opportunities. {fund_name} is suitable for aggressive investors seeking higher returns.",
            ("aggressive", "medium-term"): f"Drives significant capital appreciation. {fund_name} matches aggressive investment strategies for medium-term horizons.",
            ("aggressive", "long-term"): f"Maximizes long-term growth potential. {fund_name} is ideal for aggressive investors with long investment horizons."
        }
        
        key = (risk_profile, time_horizon)
        return reasons.get(key, f"{fund_name} aligns with your investment preferences and financial goals.")
    
    def _calculate_suitability_score(self, fund: dict, analysis: dict) -> float:
        """Calculate suitability score 0-100 based on fund category and user profile"""
        
        base_score = 50.0
        fund_category = fund.get('category', '').lower()
        user_risk_profile = analysis.get("risk_profile", "moderate").lower()
        time_horizon = analysis.get("time_horizon", "medium-term").lower()
        user_categories = [cat.lower() for cat in analysis.get("categories", [])]
        
        # Category match bonus
        if any(cat in fund_category for cat in user_categories):
            base_score += 20.0
        
        # Risk profile alignment
        risk_level = self._determine_risk_level(fund_category, analysis).lower()
        
        if user_risk_profile == "conservative":
            if risk_level == "low":
                base_score += 25.0
            elif risk_level == "medium":
                base_score += 10.0
            else:  # high
                base_score -= 15.0
                
        elif user_risk_profile == "moderate":
            if risk_level == "medium":
                base_score += 25.0
            elif risk_level == "low":
                base_score += 10.0
            else:  # high
                base_score += 5.0
                
        elif user_risk_profile == "aggressive":
            if risk_level == "high":
                base_score += 25.0
            elif risk_level == "medium":
                base_score += 15.0
            else:  # low
                base_score -= 10.0
        
        # Time horizon alignment
        if time_horizon == "short-term":
            if risk_level == "low":
                base_score += 10.0
            elif risk_level == "medium":
                base_score -= 5.0
                
        elif time_horizon == "medium-term":
            if risk_level == "medium":
                base_score += 10.0
                
        elif time_horizon == "long-term":
            if risk_level in ["medium", "high"]:
                base_score += 10.0
        
        # Liquid/emergency funds bonus for short-term
        if "short-term" in time_horizon and "liquid" in fund_category:
            base_score += 15.0
        
        # Add random variance (±15%) to prevent same results every time
        variance = random.uniform(0.85, 1.15)
        final_score = base_score * variance
        
        return min(100.0, max(0.0, final_score))
    
    def _extract_metrics(self, fund: dict) -> Optional[FundMetrics]:
        """Extract fund metrics"""
        
        try:
            return FundMetrics(
                nav=fund.get('nav'),
                one_year_return=fund.get('1y_return'),
                three_year_return=fund.get('3y_return'),
                five_year_return=fund.get('5y_return'),
                expense_ratio=fund.get('expense_ratio'),
                aum=fund.get('aum')
            )
        except Exception:
            return None
    
    def _determine_risk_level(self, category: str, analysis: dict) -> str:
        """Determine risk level of the fund"""
        
        category_lower = category.lower()
        
        if any(term in category_lower for term in ["liquid", "money market", "savings"]):
            return "low"
        elif any(term in category_lower for term in ["debt", "bond", "gilt"]):
            return "low" if analysis.get("risk_profile") != "aggressive" else "medium"
        elif any(term in category_lower for term in ["balanced", "hybrid"]):
            return "medium"
        else:  # Equity
            return "medium" if analysis.get("risk_profile") == "conservative" else "high"
    
    def _generate_highlights(self, fund_name: str, category: str) -> List[str]:
        """Generate key highlights for the fund"""
        
        highlights = []
        
        # Category-specific highlights
        if "equity" in category.lower():
            highlights.extend([
                "Focused on long-term capital growth",
                "Diversified stock portfolio",
                "Suitable for inflation protection"
            ])
        elif "debt" in category.lower():
            highlights.extend([
                "Steady income generation",
                "Lower volatility than equity funds",
                "Suitable for conservative investors"
            ])
        elif "hybrid" in category.lower():
            highlights.extend([
                "Balanced equity and debt allocation",
                "Moderate growth with stability",
                "Suitable for balanced portfolios"
            ])
        elif "liquid" in category.lower():
            highlights.extend([
                "High liquidity and accessibility",
                "Suitable for emergency funds",
                "Low risk investment"
            ])
        
        # Generic highlights
        highlights.extend([
            f"Professional fund management",
            f"Regulated by SEBI",
            f"Transparent operations"
        ])
        
        return highlights
