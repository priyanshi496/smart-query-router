# Question Routing: SERP API vs LLM

## How It Works Now

Your code now implements **CONDITIONAL ROUTING**:

### Route 1: SERP API (Direct Web Search)
**When:** Question contains search triggers
**Process:** 
1. Detect search keywords in question
2. Call SERP API directly
3. Return formatted search results
4. **NO LLM is called**

**Example Questions:**
- "What is the weather today?"
- "Latest news about AI"
- "Current stock price of Tesla"
- "Recent developments in quantum computing"
- "What happened in the news today?"

**Response Format:**
```
Based on current web search results:

1. [Title]
   [Snippet]
   Source: [URL]

2. [Title]
   [Snippet]
   Source: [URL]
```

### Route 2: LLM (HuggingFace Model)
**When:** Question does NOT contain search triggers
**Process:**
1. Build prompt from question
2. Call HuggingFace LLM
3. Clean and return LLM response
4. **NO SERP API is called**

**Example Questions:**
- "What is 2+2?"
- "Define machine learning"
- "Explain Python functions"
- "What is object-oriented programming?"
- "How do you write a loop?"

**Response Format:**
```
[Direct answer from LLM]
```

## Search Triggers

Questions containing these keywords/phrases trigger SERP API:
- "search for"
- "look up"
- "find information about"
- "what's the latest"
- "current news"
- "recent"
- "today"
- "2024", "2025"
- "latest news"
- "weather"
- "stock price"
- "news about"
- "what happened"
- "current events"
- "breaking news"
- "update on"
- "recent developments"

## Code Flow

```
User Question
     |
     v
should_use_search()?
     |
     +---> YES --> SERP API --> Format Results --> Return
     |
     +---> NO  --> LLM --> Clean Response --> Return
```

## Testing

Run the routing test:
```bash
python test_routing.py
```

This verifies that questions are correctly routed to either SERP or LLM.

## Configuration

### SERP API Setup
1. Get API key from https://serpapi.com/
2. Add to `.env`: `SERPAPI_API_KEY=your_key_here`

### LLM Setup
1. Get HuggingFace token from https://huggingface.co/
2. Add to `.env`: `HUGGINGFACEHUB_API_TOKEN=your_token_here`

## Key Difference from Before

**BEFORE:** Always called LLM, sometimes with SERP results as context
**NOW:** Either SERP OR LLM, never both for the same question
