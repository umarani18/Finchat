# Mutual Fund Suggestion System - Quick Start

## ⚡ 5-Minute Setup

### Backend Setup
```bash
cd mutual-fund-suggestion-system/backend

# Install dependencies
pip install -r requirements.txt

# Run server (starts on http://localhost:8000)
python main.py
```

### Frontend Setup (in new terminal)
```bash
cd mutual-fund-suggestion-system/frontend

# Install dependencies
npm install

# Run dev server (starts on http://localhost:3000)
npm run dev
```

## 🔍 Testing the System

### Open in Browser
- Frontend: http://localhost:3000
- API Docs: http://localhost:8000/docs

### Test Query
```
Try this prompt: "I have 50,000 rupees and want to invest for 5 years 
with moderate risk for regular returns"
```

## 📊 Expected Output

The system will return:
1. **3+ Mutual Fund Recommendations**
   - Fund name and code
   - Category (Equity, Debt, Hybrid, etc.)
   - Risk level (Low, Medium, High)
   - Suitability score (0-100)

2. **Educational Explanations**
   - Why this fund is recommended
   - How the fund works
   - Key highlights
   - Fund metrics (NAV, returns, etc.)

3. **Risk Assessment**
   - Automatically detects risk profile from prompt
   - Matches funds to risk tolerance
   - Suggests appropriate fund types

## 📁 Project Structure

```
mutual-fund-suggestion-system/
├── backend/
│   ├── main.py                 # FastAPI server
│   ├── agents/
│   │   └── mf_agent.py        # AI Agent
│   ├── services/
│   │   └── mf_service.py      # MFAPI Client
│   ├── models/
│   │   └── recommendation.py   # Data models
│   ├── utils/
│   │   └── logger.py          # Logging setup
│   ├── requirements.txt         # Dependencies
│   ├── .env                     # Configuration
│   └── README.md
│
├── frontend/
│   ├── app/
│   │   ├── page.js            # Home page
│   │   ├── layout.js          # Root layout
│   │   └── globals.css        # Global styles
│   ├── components/
│   │   ├── SearchForm.js      # Search component
│   │   ├── RecommendationsList.js
│   │   ├── LoadingSpinner.js
│   │   ├── Header.js
│   │   └── Footer.js
│   ├── package.json
│   ├── next.config.js
│   ├── tailwind.config.js
│   └── README.md
│
├── COMPLETE_GUIDE.md           # Full documentation
└── QUICK_START.md              # This file
```

## 🎯 Key Features

✅ **AI-Powered**: Uses Mistral-7B (free open-source LLM)
✅ **Real Data**: Fetches actual mutual fund info from MFAPI
✅ **Smart Analysis**: Understands investment goals from natural language
✅ **3+ Recommendations**: Always returns at least 3 funds
✅ **Educational**: Explains funds clearly (not financial advice)
✅ **Beautiful UI**: Modern, responsive Next.js interface
✅ **RESTful API**: Well-documented FastAPI backend

## 🔧 API Endpoints

```
POST   /api/v1/suggest              Get recommendations
GET    /api/v1/mutual-funds         List funds
GET    /api/v1/fund-details/{code}  Fund details
GET    /api/v1/categories           Available categories
GET    /health                       Health check
```

## 🚀 Production Deployment

### Backend (FastAPI)
```bash
# Install gunicorn
pip install gunicorn

# Run with gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 main:app
```

### Frontend (Next.js)
```bash
# Build
npm run build

# Start
npm start
```

## 🔗 Integration Points

### External APIs
- **MFAPI**: Mutual fund data (`https://mfapi.in`)
- **Hugging Face**: LLM model (`mistralai/Mistral-7B-Instruct-v0.2`)

### Technologies
- FastAPI (Backend)
- Next.js (Frontend)
- Transformers (LLM)
- Tailwind CSS (Styling)
- Pydantic (Validation)

## ⚠️ Important Notes

**Educational Tool Only**
- Not a financial advisor
- Not a prediction tool
- Always consult professionals
- User responsible for decisions

**Data Attribution**
- Funds: MFAPI
- AI: Mistral-7B (Open Source)
- Always verify current data

## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| Backend won't start | Check Python 3.8+, port 8000 free |
| Frontend can't connect | Verify .env.local has correct API URL |
| LLM model fails | Download from Hugging Face manually |
| MFAPI timeout | Check internet, increase timeout in .env |

## 📚 Documentation

- Full Guide: `COMPLETE_GUIDE.md`
- Backend README: `backend/README.md`
- Frontend README: `frontend/README.md`

## 🎓 How It Works

1. **User enters investment goal** (e.g., "5-year plan, moderate risk")
2. **Backend analyzes** the prompt for risk profile, time horizon, etc.
3. **Searches MFAPI** for relevant mutual funds
4. **LLM generates** educational explanations
5. **Scores & ranks** recommendations
6. **Returns 3+ funds** with full details

## 💡 Example Prompts

- "I'm a beginner with 30,000 rupees for 10 years"
- "Safe investment for my child's education in 5 years"
- "Aggressive growth fund for next 20 years"
- "Emergency fund with high liquidity"
- "Retirement planning with regular income"

---

**Ready to go?** Start with the 5-minute setup above! 🚀

For detailed information, see `COMPLETE_GUIDE.md`
