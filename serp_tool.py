# serp_tool.py
import os
import requests
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

class SerpTool:
    def __init__(self):
        self.api_key = os.getenv("SERPAPI_API_KEY")
        self.base_url = "https://serpapi.com/search"
    
    def search(self, query: str, num_results: int = 5) -> Dict:
        """
        Search using SerpAPI and return formatted results
        """
        if not self.api_key or self.api_key == "your_serpapi_key_here":
            return {
                "error": "SERP API key not configured. Please add your SerpAPI key to .env file",
                "results": []
            }
        
        params = {
            "q": query,
            "api_key": self.api_key,
            "engine": "google",
            "num": num_results,
            "gl": "us",
            "hl": "en"
        }
        
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            data = response.json()
            
            # Extract organic results
            organic_results = data.get("organic_results", [])
            
            formatted_results = []
            for result in organic_results[:num_results]:
                formatted_results.append({
                    "title": result.get("title", ""),
                    "link": result.get("link", ""),
                    "snippet": result.get("snippet", ""),
                    "position": result.get("position", 0)
                })
            
            return {
                "query": query,
                "results": formatted_results,
                "total_results": len(formatted_results)
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "error": f"Search request failed: {str(e)}",
                "results": []
            }
        except Exception as e:
            return {
                "error": f"Search processing failed: {str(e)}",
                "results": []
            }

def should_use_search(user_message: str) -> bool:
    """
    Determine if the user message requires web search
    """
    search_triggers = [
        "search for", "look up", "find information about", "what's the latest",
        "current news", "recent", "today", "2024", "2025", "latest news",
        "weather", "stock price", "news about", "what happened",
        "current events", "breaking news", "update on", "recent developments"
    ]
    
    message_lower = user_message.lower()
    return any(trigger in message_lower for trigger in search_triggers)

def format_search_results(search_data: Dict) -> str:
    """
    Format search results into a readable string for the LLM
    """
    if "error" in search_data:
        return f"Search Error: {search_data['error']}"
    
    results = search_data.get("results", [])
    if not results:
        return "No search results found."
    
    formatted = f"Search results for '{search_data.get('query', '')}':\n\n"
    
    for i, result in enumerate(results, 1):
        formatted += f"{i}. {result['title']}\n"
        formatted += f"   {result['snippet']}\n"
        formatted += f"   Source: {result['link']}\n\n"
    
    return formatted