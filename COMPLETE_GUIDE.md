# Mutual Fund Suggestion System - Complete Guide

## 📋 Project Overview

A comprehensive, production-level mutual fund suggestion system built with:
- **Backend**: FastAPI + Free Open-Source LLM (Mistral-7B)
- **Frontend**: Next.js with Tailwind CSS
- **Data Source**: MFAPI for real mutual fund data
- **AI**: Transformers library with Hugging Face models

### Key Features

✅ **3+ Accurate Recommendations** - Always returns at least 3 mutual fund suggestions
✅ **AI-Powered Explanations** - Uses free open-source LLM for educational content
✅ **Real Fund Data** - Fetches actual mutual fund information via MFAPI
✅ **Smart Analysis** - Analyzes user input to understand investment goals
✅ **Risk Assessment** - Recommends funds based on risk profile
✅ **Educational Tool** - Provides explanations, not predictions
✅ **Beautiful UI** - Modern, responsive design with Tailwind CSS
✅ **RESTful API** - Clean, documented API endpoints

---

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────────────────┐
│                     Frontend (Next.js)                       │
│  - User Interface                                             │
│  - Form Input & Validation                                    │
│  - Results Display                                            │
│  - Responsive Design                                          │
└──────────────────────┬──────────────────────────────────────┘
                       │ HTTP/REST
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                Backend (FastAPI)                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ API Endpoints                                            │  │
│  │ - POST /api/v1/suggest                                  │  │
│  │ - GET /api/v1/mutual-funds                              │  │
│  │ - GET /api/v1/fund-details/{code}                       │  │
│  │ - GET /api/v1/categories                                │  │
│  └────────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ Agentic AI System (MF Agent)                             │  │
│  │ - Input Analysis                                         │  │
│  │ - Fund Search & Ranking                                  │  │
│  │ - LLM Integration (Mistral-7B)                           │  │
│  │ - Recommendation Generation                              │  │
│  └────────────────────────────────────────────────────────┘  │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ Services & Utilities                                     │  │
│  │ - MFAPI Client                                           │  │
│  │ - Data Processing                                        │  │
│  │ - Logging                                                │  │
│  └────────────────────────────────────────────────────────┘  │
└──────────────────────┬──────────────────────────────────────┘
                       │ API Call
                       ▼
        ┌──────────────────────────────┐
        │    MFAPI (Data Source)       │
        │  Mutual Fund Database        │
        └──────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────┐
│ Hugging Face / Transformers Library      │
│ - Mistral-7B Model                       │
│ - Free Open-Source LLM                   │
└──────────────────────────────────────────┘
```

### Agentic AI Workflow

```
User Input (Prompt)
        │
        ▼
┌─────────────────────┐
│  Step 1: Analyze    │
│  User Input         │
│  - Risk Profile     │
│  - Time Horizon     │
│  - Categories       │
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  Step 2: Search     │
│  Relevant Funds     │
│  - Query MFAPI      │
│  - Filter Results   │
└─────────────────────┘
        │
        ▼
┌─────────────────────┐
│  Step 3: Generate   │
│  Recommendations    │
│  - LLM Explanations │
│  - Scoring          │
└─────────────────────┘
        │
        ▼
3+ Mutual Fund Recommendations
(Ranked by Suitability)
```

---

## 🚀 Setup & Installation

### Prerequisites

- Python 3.8+
- Node.js 16+
- pip (Python package manager)
- npm or yarn (Node package manager)

### Step 1: Backend Setup

#### 1.1 Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

This installs:
- FastAPI & Uvicorn (Web framework)
- Pydantic (Data validation)
- Transformers & Torch (LLM support)
- Aiohttp (Async HTTP client)
- Python-dotenv (Environment management)

#### 1.2 Configure Environment

```bash
# .env is already created with defaults
cat .env
```

Environment variables:
```
MFAPI_BASE_URL=https://mfapi.in
MFAPI_TIMEOUT=30
MODEL_NAME=mistral-7b-instruct-v0.2
HF_MODEL_ID=mistralai/Mistral-7B-Instruct-v0.2
DEBUG=True
LOG_LEVEL=INFO
```

#### 1.3 Run Backend Server

```bash
python main.py
```

Server will start on: `http://localhost:8000`

API Documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Step 2: Frontend Setup

#### 2.1 Install Dependencies

```bash
cd frontend
npm install
```

#### 2.2 Configure Environment

Create `.env.local`:
```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

#### 2.3 Run Development Server

```bash
npm run dev
```

Frontend will be available at: `http://localhost:3000`

---

## 📚 API Documentation

### Endpoint 1: Get Recommendations

**POST** `/api/v1/suggest`

Get mutual fund suggestions based on user prompt.

**Request Body:**
```json
{
  "prompt": "I have 50000 rupees and want to invest for 5 years with moderate risk for regular returns and long-term growth",
  "investment_amount": 50000,
  "risk_profile": "moderate",
  "time_horizon": "medium-term",
  "preferences": ["equity", "growth"]
}
```

**Response (200 OK):**
```json
{
  "status": "success",
  "recommendations": [
    {
      "rank": 1,
      "fund_name": "HDFC Growth Fund",
      "fund_code": "120...",
      "category": "Equity",
      "sub_category": "Large Cap",
      "reason": "Recommended for long-term growth...",
      "explanation": "This is an equity fund that...",
      "key_highlights": [
        "Focused on long-term capital growth",
        "Diversified stock portfolio",
        "Professional fund management"
      ],
      "metrics": {
        "nav": 1234.56,
        "one_year_return": 15.5,
        "expense_ratio": 0.65
      },
      "risk_level": "medium",
      "suitability_score": 87.5,
      "url": "https://..."
    },
    // ... 2 more recommendations
  ],
  "timestamp": "2024-01-28T10:00:00",
  "educational_note": "This is an educational tool...",
  "total_recommendations": 3
}
```

### Endpoint 2: List Mutual Funds

**GET** `/api/v1/mutual-funds?category=equity&limit=10`

**Response:**
```json
{
  "status": "success",
  "count": 10,
  "funds": [
    {
      "code": "120...",
      "name": "HDFC Growth Fund",
      "category": "Equity",
      "amc": "HDFC Asset Management"
    }
  ]
}
```

### Endpoint 3: Get Fund Details

**GET** `/api/v1/fund-details/{fund_code}`

**Response:**
```json
{
  "status": "success",
  "fund": {
    "name": "HDFC Growth Fund",
    "nav": 1234.56,
    "aum": 15000,
    "category": "Equity",
    "launch_date": "2015-01-15"
  }
}
```

### Endpoint 4: Get Categories

**GET** `/api/v1/categories`

**Response:**
```json
{
  "status": "success",
  "categories": {
    "equity": "Equity Funds",
    "debt": "Debt Funds",
    "hybrid": "Hybrid Funds",
    "liquid": "Liquid Funds"
  }
}
```

### Endpoint 5: Health Check

**GET** `/health`

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-01-28T10:00:00",
  "version": "1.0.0"
}
```

---

## 🎯 Usage Examples

### Example 1: Conservative Investor

**Query:**
```
I'm nearing retirement and want a safe investment. I have 100,000 rupees 
and need stable income. I prefer government-backed investments.
```

**Expected Result:**
- Recommendation 1: Gilt Fund (Government Securities)
- Recommendation 2: Debt Fund (Fixed Income)
- Recommendation 3: Liquid Fund (Emergency Reserve)

### Example 2: Aggressive Investor

**Query:**
```
I'm 25 years old with a 30-year investment horizon. I want maximum growth 
potential. I can tolerate high volatility. I have 200,000 rupees to invest.
```

**Expected Result:**
- Recommendation 1: Large Cap Equity Fund
- Recommendation 2: Mid Cap Equity Fund
- Recommendation 3: Sector-Specific Growth Fund

### Example 3: Balanced Investor

**Query:**
```
I need balanced growth for my 10-year financial goal. I have 75,000 rupees 
and moderate risk tolerance. I want both growth and stability.
```

**Expected Result:**
- Recommendation 1: Balanced/Hybrid Fund
- Recommendation 2: Multi-Asset Fund
- Recommendation 3: Debt Fund (for stability)

---

## 🤖 AI Agent Details

### Mistral-7B Model

- **Type**: Free, open-source LLM
- **Source**: Hugging Face
- **Size**: 7 billion parameters
- **Language**: Multilingual (including Hindi for future)
- **License**: Apache 2.0

### Agent Workflow

1. **Input Analysis**
   - Extracts risk profile
   - Detects fund category preferences
   - Identifies time horizon
   - Calculates investment amount

2. **Fund Search**
   - Queries MFAPI for relevant funds
   - Filters by detected categories
   - Ranks by relevance

3. **Explanation Generation**
   - Uses LLM to create explanations
   - Falls back to templates if needed
   - Ensures clarity for users

4. **Recommendation Ranking**
   - Calculates suitability score (0-100)
   - Considers fund performance
   - Matches user preferences
   - Returns top 3

---

## 📊 Data Models

### MutualFundRecommendation

```python
{
  "rank": int,                    # 1-3
  "fund_name": str,               # Fund name
  "fund_code": str,               # Unique identifier
  "category": str,                # Equity, Debt, etc.
  "sub_category": str | null,     # Large Cap, Mid Cap, etc.
  "reason": str,                  # Why recommended
  "explanation": str,             # Educational explanation
  "key_highlights": [str],        # Features list
  "metrics": FundMetrics,         # NAV, returns, etc.
  "risk_level": str,              # low, medium, high
  "suitability_score": float,     # 0-100
  "url": str | null               # Fund information link
}
```

### FundMetrics

```python
{
  "nav": float | null,            # Net Asset Value
  "one_year_return": float | null,
  "three_year_return": float | null,
  "five_year_return": float | null,
  "expense_ratio": float | null,
  "aum": float | null             # Assets Under Management
}
```

---

## 🎨 Frontend Features

### User Interface

1. **Header Section**
   - Navigation menu
   - Brand identity

2. **Hero Section**
   - Introduction
   - Value proposition

3. **Search Form**
   - Text input for goals
   - Investment amount
   - Risk profile selector
   - Time horizon selector
   - Advanced options

4. **Results Display**
   - Ranked recommendations
   - Fund details
   - Metrics display
   - Key highlights
   - Links to fund information

5. **Footer**
   - Disclaimers
   - Links
   - Data attribution

### Responsive Design

- **Mobile**: Single column, optimized for phones
- **Tablet**: Two columns, balanced layout
- **Desktop**: Three columns, full-featured display

---

## ⚙️ Configuration & Customization

### Backend Configuration

**models/recommendation.py**
- Add custom fields to recommendations
- Modify data models as needed

**agents/mf_agent.py**
- Adjust LLM model: Change `HF_MODEL_ID`
- Modify recommendation logic
- Customize scoring algorithm
- Adjust risk detection keywords

**services/mf_service.py**
- Add new MFAPI endpoints
- Implement caching
- Add new data sources

### Frontend Customization

**components/SearchForm.js**
- Add/remove form fields
- Customize validation
- Modify risk profiles

**components/RecommendationsList.js**
- Change display format
- Modify card layout
- Update styling

**app/page.js**
- Add new sections
- Customize hero text
- Modify layout

---

## 📈 Performance Considerations

### Backend Optimization

1. **Async Operations**
   - Uses async/await for non-blocking I/O
   - Supports concurrent requests

2. **Caching**
   - Implement Redis for fund data caching
   - Reduce MFAPI calls

3. **Database**
   - Add PostgreSQL for user data
   - Store recommendation history

### Frontend Optimization

1. **Code Splitting**
   - Next.js automatic code splitting
   - Lazy load components

2. **Image Optimization**
   - Next.js Image component
   - Automatic format conversion

3. **Caching**
   - Browser caching
   - Service Workers for PWA

---

## 🔒 Security Best Practices

### Backend Security

1. CORS configuration (currently open - restrict in production)
2. Input validation with Pydantic
3. Error handling without leaking sensitive info
4. Rate limiting (to be implemented)
5. HTTPS enforcement in production

### Frontend Security

1. No sensitive data in localStorage
2. HTTPS only in production
3. Content Security Policy headers
4. XSS protection

---

## 🧪 Testing

### Backend Testing

```bash
# Install pytest
pip install pytest pytest-httpx

# Run tests
pytest
```

### Frontend Testing

```bash
# Install Jest
npm install --save-dev jest @testing-library/react

# Run tests
npm test
```

---

## 📝 Important Disclaimers

### Educational Tool Only

⚠️ **Critical**: This system is **NOT** a financial advisory tool or prediction engine.

- Recommendations are educational suggestions only
- Not intended to replace qualified financial advisors
- Past performance ≠ future results
- Always consult professionals before investing
- User responsible for all investment decisions

### Data Attribution

- Mutual fund data: MFAPI
- AI Model: Mistral-7B (Open Source)
- Data accuracy: Not guaranteed
- Real-time data may vary

---

## 🚀 Deployment

### Docker Deployment

Create `Dockerfile` for backend:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Build and run:
```bash
docker build -t mf-suggestion-backend .
docker run -p 8000:8000 mf-suggestion-backend
```

### Cloud Deployment

**Backend (FastAPI):**
- Heroku
- AWS EC2
- Google Cloud Run
- Azure App Service

**Frontend (Next.js):**
- Vercel (recommended)
- Netlify
- GitHub Pages
- AWS S3 + CloudFront

---

## 🔄 Future Enhancements

### Phase 2 Features

1. **User Accounts**
   - Save preferences
   - Track recommendations
   - Bookmark funds

2. **Advanced Analytics**
   - Portfolio comparison
   - Performance tracking
   - Risk assessment questionnaire

3. **Multi-Language Support**
   - Hindi, Tamil, Telugu, etc.
   - Localized content

4. **Mobile App**
   - React Native
   - Push notifications
   - Offline support

5. **Integration**
   - Payment gateways
   - Broker APIs
   - Email notifications

### Phase 3 Features

1. **Machine Learning**
   - User behavior analysis
   - Personalized recommendations
   - Feedback loop integration

2. **Real-Time Data**
   - Live price updates
   - Performance alerts
   - Market news integration

3. **Community**
   - User forums
   - Fund discussions
   - Peer reviews

---

## 📞 Support & Troubleshooting

### Common Issues

**Backend won't start**
```bash
# Check Python version
python --version

# Try reinstalling dependencies
pip install -r requirements.txt --force-reinstall

# Check port 8000 is available
lsof -i :8000
```

**Frontend can't connect to backend**
```bash
# Verify API URL in .env.local
cat .env.local

# Check backend is running
curl http://localhost:8000/health

# Check CORS settings in main.py
```

**LLM model download fails**
```bash
# Download models manually
python -c "from transformers import AutoTokenizer, AutoModelForCausalLM; \
AutoTokenizer.from_pretrained('mistralai/Mistral-7B-Instruct-v0.2'); \
AutoModelForCausalLM.from_pretrained('mistralai/Mistral-7B-Instruct-v0.2')"
```

---

## 📚 Resources

- **FastAPI**: https://fastapi.tiangolo.com/
- **Next.js**: https://nextjs.org/docs
- **MFAPI**: https://mfapi.in/
- **Hugging Face**: https://huggingface.co/
- **Tailwind CSS**: https://tailwindcss.com/

---

## 📄 License

MIT License - Feel free to use and modify

---

## 👨‍💻 Contributing

Contributions welcome! Please follow:
1. Code style guidelines
2. Test coverage requirements
3. Documentation updates
4. PR description template

---

**Last Updated**: January 28, 2024
**Version**: 1.0.0
**Status**: Production Ready ✅

