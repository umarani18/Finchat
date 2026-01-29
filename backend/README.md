"""README for Backend"""

# Mutual Fund Suggestion System - Backend

This is the FastAPI backend for the Mutual Fund Suggestion System, an educational tool for getting accurate mutual fund recommendations.

## Features

- **AI Agent-based Recommendations**: Uses free open-source LLM (Mistral-7B) for generating educated mutual fund suggestions
- **MFAPI Integration**: Fetches real mutual fund data from MFAPI
- **Smart Analysis**: Analyzes user prompts to understand investment preferences
- **Educational Focus**: Provides explanations and educational content, not predictions
- **At least 3 Recommendations**: Always returns at least 3 mutual fund suggestions

## Architecture

### Components

1. **FastAPI Server** (`main.py`)
   - REST API endpoints
   - Health check
   - CORS enabled for frontend integration

2. **Mutual Fund Agent** (`agents/mf_agent.py`)
   - Agentic AI system
   - Uses Mistral-7B LLM for explanations
   - Analyzes user input
   - Generates recommendations

3. **Mutual Fund Service** (`services/mf_service.py`)
   - MFAPI client
   - Fetches fund data
   - Search and filter capabilities

4. **Data Models** (`models/recommendation.py`)
   - Type-safe data structures
   - Pydantic validation

## API Endpoints

### POST `/api/v1/suggest`
Get mutual fund suggestions based on user prompt.

**Request:**
```json
{
  "prompt": "I have 50000 rupees and want to invest for 5 years with moderate risk",
  "investment_amount": 50000,
  "risk_profile": "moderate",
  "time_horizon": "5-years",
  "preferences": ["equity", "growth"]
}
```

**Response:**
```json
{
  "status": "success",
  "recommendations": [
    {
      "rank": 1,
      "fund_name": "HDFC Growth Fund",
      "fund_code": "120...",
      "category": "Equity",
      "reason": "...",
      "explanation": "...",
      "key_highlights": [...],
      "risk_level": "medium",
      "suitability_score": 85.5
    }
  ],
  "timestamp": "2024-01-28T10:00:00",
  "educational_note": "This is an educational tool..."
}
```

### GET `/api/v1/mutual-funds`
Get list of mutual funds.

### GET `/api/v1/fund-details/{fund_code}`
Get detailed information about a specific fund.

### GET `/api/v1/categories`
Get available mutual fund categories.

### GET `/health`
Health check endpoint.

## Setup & Installation

### Requirements

- Python 3.8+
- pip

### Installation Steps

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

3. Run the server:
```bash
python main.py
```

The server will start on `http://localhost:8000`

### API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Key Technologies

- **FastAPI**: Modern web framework
- **Transformers**: For free open-source LLM (Mistral-7B)
- **MFAPI**: Mutual fund data provider
- **Pydantic**: Data validation
- **Aiohttp**: Async HTTP client

## Design Philosophy

This system follows agentic AI architecture principles:

1. **Perception**: Analyzes user input to understand investment goals
2. **Reasoning**: Uses LLM to generate educated explanations
3. **Action**: Fetches fund data and creates recommendations
4. **Learning**: Can be extended to learn from user feedback

## Educational Tool

**Important Note**: This is an educational tool for learning about mutual funds, NOT a financial prediction or advisory tool. Always consult with a qualified financial advisor before making investment decisions.

## Future Enhancements

- User feedback system
- Portfolio optimization
- Risk assessment questionnaire
- Fund comparison tools
- Historical performance analysis
- Integration with more data sources
