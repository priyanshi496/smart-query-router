# Manual Testing Guide: SERP vs LLM Routing

## Quick Test Results Summary

✅ **ALL TESTS PASSED** - Your code correctly routes between SERP and LLM!

## Test Results

### SERP API Tests (No LLM Used)
1. ✅ "What is the weather in Paris today?" → SERP API
2. ✅ "Latest news about Python programming" → SERP API  
3. ✅ "Current stock price of Apple" → SERP API

### LLM Tests (No SERP Used)
4. ✅ "What is 5 + 7?" → LLM
5. ✅ "Define polymorphism in programming" → LLM
6. ✅ "Explain how a for loop works" → LLM

## How to Verify Yourself

### Method 1: Run Automated Test
```bash
python test_complete_flow.py
```

### Method 2: Test via API

Start your server:
```bash
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Then test with curl or Postman:

#### SERP Test (should see URLs and "Source:")
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": \"test123\", \"message\": \"What is the weather today?\"}"
```

**Expected Response:**
```json
{
  "user_id": "test123",
  "reply": "Based on current web search results:\n\n1. [Title]\n   [Snippet]\n   Source: https://..."
}
```

#### LLM Test (should NOT see URLs or "Source:")
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{\"user_id\": \"test123\", \"message\": \"What is 2+2?\"}"
```

**Expected Response:**
```json
{
  "user_id": "test123",
  "reply": "The answer to 2+2 is 4."
}
```

## Key Indicators

### SERP Response Contains:
- ✅ "Based on current web search results:"
- ✅ "Source: https://..."
- ✅ Multiple numbered results
- ✅ URLs from websites

### LLM Response Contains:
- ✅ Direct answer
- ❌ NO "Source:" mentions
- ❌ NO URLs
- ❌ NO "Based on current web search results"

## Test Cases You Can Try

### Should Use SERP:
- "What's the weather in London?"
- "Latest news about AI"
- "Current stock price of Tesla"
- "Recent developments in quantum computing"
- "What happened today in sports?"
- "Search for best restaurants in NYC"

### Should Use LLM:
- "What is 10 + 5?"
- "Define encapsulation"
- "Explain recursion"
- "How do you write a Python function?"
- "What is the capital of France?" (historical fact, not current)
- "Describe object-oriented programming"

## Customizing Search Triggers

Edit `serp_tool.py` line 68-73 to add/remove triggers:

```python
search_triggers = [
    "search for", "look up", "weather", "stock price",
    "latest news", "recent", "today", "current"
    # Add your own triggers here
]
```

## Confirmation

Your implementation is correct:
- ✅ SERP questions → SERP API only (NO LLM)
- ✅ Other questions → LLM only (NO SERP)
- ✅ Never both for the same question
