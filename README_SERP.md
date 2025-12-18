# SERP Integration Guide

## Overview
Your FastAPI LangChain chatbot now includes web search capabilities using SerpAPI. The bot automatically detects when a user query requires current information and searches the web.

## Setup Instructions

### 1. Get SerpAPI Key
1. Go to https://serpapi.com/
2. Sign up for a free account
3. Get your API key from the dashboard
4. Replace `your_serpapi_key_here` in the `.env` file with your actual API key

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment
Update your `.env` file:
```
SERPAPI_API_KEY=your_actual_serpapi_key_here
```

## How It Works

### Automatic Search Detection
The bot automatically searches the web when users ask about:
- Current events ("latest news about...")
- Weather ("what's the weather today?")
- Stock prices ("current stock price of...")
- Recent developments ("recent developments in...")
- Time-sensitive information (queries containing "today", "2024", "2025", etc.)

### Search Triggers
The following phrases trigger web search:
- "search for"
- "look up"
- "find information about"
- "what's the latest"
- "current news"
- "recent"
- "today"
- "weather"
- "stock price"
- "news about"
- "what happened"
- "current events"
- "breaking news"
- "update on"
- "recent developments"

### Example Queries That Trigger Search
- "What's the weather in New York today?"
- "Latest news about artificial intelligence"
- "Current stock price of Tesla"
- "Recent developments in quantum computing"
- "What happened in the news today?"

### Example Queries That Don't Trigger Search
- "What is 2+2?"
- "Define machine learning"
- "How do you write a Python function?"
- "Explain object-oriented programming"

## Testing

Run the test script to verify functionality:
```bash
python test_serp.py
```

## API Usage

The chatbot API remains the same. Send POST requests to `/chat`:

```json
{
    "user_id": "user123",
    "message": "What's the latest news about AI?"
}
```

The bot will automatically search the web and provide current information in its response.

## Error Handling

If the SERP API key is not configured or there's a search error, the bot will:
1. Log the error
2. Fall back to answering without web search
3. Provide a helpful error message if needed

## Rate Limits

SerpAPI free tier includes:
- 100 searches per month
- Rate limit: 5 searches per second

For production use, consider upgrading to a paid plan.