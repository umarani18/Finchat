"""Data models for mutual fund recommendations"""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class FundMetrics(BaseModel):
    """Fund performance metrics"""
    nav: Optional[float] = Field(None, description="Net Asset Value")
    one_year_return: Optional[float] = Field(None, description="1-year returns %")
    three_year_return: Optional[float] = Field(None, description="3-year returns %")
    five_year_return: Optional[float] = Field(None, description="5-year returns %")
    expense_ratio: Optional[float] = Field(None, description="Expense ratio %")
    aum: Optional[float] = Field(None, description="Assets Under Management in Crores")


class MutualFundRecommendation(BaseModel):
    """Single mutual fund recommendation"""
    rank: int = Field(..., description="Recommendation rank (1-3)")
    fund_name: str = Field(..., description="Name of the mutual fund")
    fund_code: str = Field(..., description="Fund identifier/code")
    category: str = Field(..., description="Fund category (e.g., Equity, Debt, Hybrid)")
    sub_category: Optional[str] = Field(None, description="Sub-category if available")
    reason: str = Field(..., description="Detailed reason for recommendation")
    explanation: str = Field(..., description="Educational explanation about the fund")
    key_highlights: List[str] = Field(..., description="Key highlights of the fund")
    metrics: Optional[FundMetrics] = Field(None, description="Fund metrics")
    risk_level: str = Field(..., description="Risk level: low, medium, high")
    suitability_score: float = Field(..., ge=0, le=100, description="Suitability score 0-100")
    url: Optional[str] = Field(None, description="Fund information URL")


class SuggestionResponse(BaseModel):
    """Response model for suggestion endpoint"""
    status: str = Field(..., description="Response status")
    recommendations: List[MutualFundRecommendation] = Field(..., description="List of recommendations")
    timestamp: str = Field(..., description="Response timestamp")
    educational_note: str = Field(..., description="Educational disclaimer")
    total_recommendations: int = Field(..., description="Total number of recommendations")
    
    class Config:
        json_schema_extra = {
            "example": {
                "status": "success",
                "recommendations": [],
                "timestamp": "2024-01-28T10:00:00",
                "educational_note": "This is an educational tool...",
                "total_recommendations": 3
            }
        }


class MutualFund(BaseModel):
    """Mutual fund basic information"""
    code: str = Field(..., description="Fund code")
    name: str = Field(..., description="Fund name")
    category: str = Field(..., description="Fund category")
    amc: Optional[str] = Field(None, description="Asset Management Company")
    nav: Optional[float] = Field(None, description="Current NAV")
    launch_date: Optional[str] = Field(None, description="Fund launch date")


class CategoryInfo(BaseModel):
    """Category information"""
    name: str
    count: int
    description: Optional[str] = None
