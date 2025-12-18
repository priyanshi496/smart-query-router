# FastAPI LangChain Router

An intelligent chatbot API that automatically routes queries between web search (SERP API) and local LLM based on query type, built with FastAPI and LangChain.

## Features

- **Intelligent Query Routing**: Automatically detects whether to use web search or LLM
- **SERP API Integration**: Real-time web search for current information
- **LangChain LLM**: Local language model for general knowledge queries
- **PostgreSQL Memory**: Persistent chat history storage
- **RESTful API**: Clean FastAPI endpoints for chat and memory retrieval

## Architecture

```
User Query → Route Detection → SERP API (current info) OR LLM (general knowledge) → Response
                    ↓
            PostgreSQL Database (chat history)
```

## Quick Start

### Prerequisites

- Python 3.8+
- PostgreSQL database
- HuggingFace API token
- SERP API key

### Installation

1. **Clone and setup**:
```bash
git clone <repository-url>
cd fastapi_lanchain
pip install -r requirements.txt
```

2. **Configure environment**:
```bash
cp .env.example .env
# Edit .env with your credentials
```

3. **Setup database**:
```bash
python create_tables.py
```

4. **Run server**:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

## Configuration

Create `.env` file:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/chatbot

# LLM
HUGGINGFACE_REPO_ID=Qwen/Qwen2.5-7B-Instruct
HUGGINGFACEHUB_API_TOKEN=your_hf_token

# SERP API
SERPAPI_API_KEY=your_serp_api_key

# Server
APP_HOST=0.0.0.0
APP_PORT=8000
```

## API Endpoints

### Chat
```http
POST /chat
Content-Type: application/json

{
  "user_id": "user123",
  "message": "What's the weather in Paris?"
}
```

### Get Chat History
```http
GET /memory/{user_id}?limit=50
```

## Query Routing Logic

**SERP API** (web search) for:
- Weather queries
- Current news
- Stock prices
- Recent events
- Real-time information

**LLM** (local model) for:
- Math calculations
- Programming concepts
- General knowledge
- Explanations
- Historical facts

## Testing

Run the complete flow test:
```bash
python test_complete_flow.py
```

Test routing logic:
```bash
python test_routing.py
```

Test SERP API:
```bash
python test_serp.py
```

## Project Structure

```
├── main.py              # FastAPI application
├── langchain_setup.py   # LLM configuration
├── serp_tool.py         # SERP API integration
├── database.py          # Database connection
├── database_models.py   # SQLAlchemy models
├── models.py            # Pydantic models
├── create_tables.py     # Database initialization
├── test_*.py           # Test files
└── requirements.txt     # Dependencies
```

## Dependencies

- **FastAPI**: Web framework
- **LangChain**: LLM orchestration
- **SQLAlchemy**: Database ORM
- **PostgreSQL**: Database
- **HuggingFace**: LLM provider
- **SERP API**: Web search

## License

MIT License