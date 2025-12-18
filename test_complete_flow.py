# test_complete_flow.py
import sys
from langchain_setup import generate_response_for_user
from serp_tool import should_use_search

def test_complete_flow():
    """Test complete flow to verify SERP vs LLM routing"""
    
    print("=" * 70)
    print("TESTING COMPLETE FLOW: SERP API vs LLM")
    print("=" * 70)
    
    test_cases = [
        # SERP API cases (should NOT use LLM)
        {
            "question": "What is the weather in Paris today?",
            "expected_route": "SERP",
            "check_for": ["Based on current web search results", "Source:", "http"]
        },
        {
            "question": "Latest news about Python programming",
            "expected_route": "SERP",
            "check_for": ["Based on current web search results", "Source:", "http"]
        },
        {
            "question": "Current stock price of Apple",
            "expected_route": "SERP",
            "check_for": ["Based on current web search results", "Source:", "http"]
        },
        
        # LLM cases (should NOT use SERP)
        {
            "question": "What is 5 + 7?",
            "expected_route": "LLM",
            "check_for_not": ["Based on current web search results", "Source:", "http"]
        },
        {
            "question": "Define polymorphism in programming",
            "expected_route": "LLM",
            "check_for_not": ["Based on current web search results", "Source:", "http"]
        },
        {
            "question": "Explain how a for loop works",
            "expected_route": "LLM",
            "check_for_not": ["Based on current web search results", "Source:", "http"]
        },
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n{'='*70}")
        print(f"TEST CASE {i}: {test['expected_route']} Route")
        print(f"{'='*70}")
        print(f"Question: {test['question']}")
        
        # Check routing detection
        will_search = should_use_search(test['question'])
        detected_route = "SERP" if will_search else "LLM"
        
        print(f"\nDetected Route: {detected_route}")
        print(f"Expected Route: {test['expected_route']}")
        
        if detected_route != test['expected_route']:
            print("[FAIL] ROUTING FAILED!")
            continue
        else:
            print("[PASS] Routing correct")
        
        # Get actual response
        print(f"\nCalling {detected_route}...")
        response = generate_response_for_user("test_user", test['question'])
        
        print(f"\nResponse Preview (first 300 chars):")
        print("-" * 70)
        print(response[:300] + ("..." if len(response) > 300 else ""))
        print("-" * 70)
        
        # Verify response content
        if test['expected_route'] == "SERP":
            # Check for SERP indicators
            has_serp_markers = any(marker in response for marker in test['check_for'])
            if has_serp_markers:
                print("[PASS] Response contains SERP markers (Source, URLs)")
                print("[PASS] SERP API was used (NOT LLM)")
            else:
                print("[FAIL] Response missing SERP markers - LLM might have been used!")
        
        else:  # LLM route
            # Check that SERP markers are NOT present
            has_serp_markers = any(marker in response for marker in test.get('check_for_not', []))
            if not has_serp_markers:
                print("[PASS] Response has NO SERP markers")
                print("[PASS] LLM was used (NOT SERP API)")
            else:
                print("[FAIL] Response has SERP markers - SERP API might have been used!")
    
    print(f"\n{'='*70}")
    print("TESTING COMPLETE")
    print(f"{'='*70}")
    print("\nKEY INDICATORS:")
    print("- SERP responses contain: 'Based on current web search results', 'Source:', URLs")
    print("- LLM responses contain: Direct answers without web sources")

if __name__ == "__main__":
    test_complete_flow()
