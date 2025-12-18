from dotenv import load_dotenv
import os
import re

from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

from database import SessionLocal
import database_models
from sqlalchemy.orm import Session
from serp_tool import SerpTool, should_use_search, format_search_results


load_dotenv()
HUGGINGFACE_REPO_ID = os.getenv("HUGGINGFACE_REPO_ID", "meta-llama/Llama-3.2-3B-Instruct")
HUGGINGFACE_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN", None)


llm = HuggingFaceEndpoint(
    repo_id=HUGGINGFACE_REPO_ID,
    task="text-generation",
    temperature=0.3,
    max_new_tokens=100,
    repetition_penalty=1.2,
    huggingfacehub_api_token=HUGGINGFACE_API_TOKEN
)
chat_model = ChatHuggingFace(llm=llm)


def get_recent_history(user_id: str, limit: int = 4):
    db: Session = SessionLocal()
    try:
        rows = (db.query(database_models.ChatMessage)
                  .filter(database_models.ChatMessage.user_id == user_id)
                  .order_by(database_models.ChatMessage.created_at.desc())
                  .limit(limit)
                  .all())
        rows = list(reversed(rows))
        return [{"role": r.role, "content": r.content} for r in rows]
    finally:
        db.close()
        

def build_simple_prompt(user_message: str, search_context: str = "") -> str:
    """Build a simple, clean prompt to avoid garbled output"""
    if search_context:
        return f"Question: {user_message}\n\nSearch Information:\n{search_context}\n\nAnswer:"
    else:
        return f"Question: {user_message}\nAnswer:"


def clean_response(text: str) -> str:
    """Clean the model response to remove garbled text"""
    if not text:
        return "I'm sorry, I couldn't generate a proper response."
    
    # Remove common artifacts
    text = text.strip()
    
    # Split into sentences and keep only clean ones
    sentences = re.split(r'[.!?]+', text)
    clean_sentences = []
    
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            # Check if sentence is mostly readable (English characters, spaces, punctuation)
            readable_chars = sum(1 for c in sentence if c.isalnum() or c.isspace() or c in '.,!?-()[]{}:;"\'`')
            total_chars = len(sentence)
            
            if total_chars > 0 and (readable_chars / total_chars) > 0.8:
                clean_sentences.append(sentence)
            else:
                # Stop at first garbled sentence
                break
    
    result = '. '.join(clean_sentences)
    if result and not result.endswith(('.', '!', '?')):
        result += '.'
    
    return result if result else "I apologize, but I couldn't provide a clear answer to your question."


def call_model(prompt: str) -> str:
    """Call the model with error handling and response cleaning"""
    try:
        result = chat_model.invoke(prompt)
        reply_text = result.content
        return clean_response(reply_text)
    except Exception as e:
        return "I encountered an error while processing your request. Please try again."


def generate_response_for_user(user_id: str, user_message: str) -> str:
    """
    Generate response: Use SERP API for suitable questions, otherwise use LLM.
    """
    try:
        # Check if we need to search the web
        if should_use_search(user_message):
            # Use SERP API directly - NO LLM
            serp_tool = SerpTool()
            search_results = serp_tool.search(user_message, num_results=3)
            
            if "error" in search_results:
                return f"I tried to search for current information but encountered an error: {search_results['error']}"
            
            # Format and return SERP results directly
            results = search_results.get("results", [])
            if not results:
                return "I searched for current information but couldn't find relevant results. Please try rephrasing your question."
            
            # Build response from search results
            response = f"Based on current web search results:\n\n"
            for i, result in enumerate(results[:3], 1):
                response += f"{i}. {result['title']}\n"
                response += f"   {result['snippet']}\n"
                response += f"   Source: {result['link']}\n\n"
            
            return response.strip()
        
        else:
            # Use LLM for non-search questions
            prompt = build_simple_prompt(user_message)
            response = call_model(prompt)
            return response
        
    except Exception as e:
        return "I'm sorry, I encountered an error while processing your request. Please try again."