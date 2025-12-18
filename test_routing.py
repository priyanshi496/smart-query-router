# test_routing.py
from langchain_setup import generate_response_for_user
from serp_tool import should_use_search

def test_routing():
    """Test if questions are routed correctly between SERP and LLM"""
    
    test_cases = [
        ("What is the weather today?", True, "SERP"),
        ("What is 2+2?", False, "LLM"),
        ("Latest news about AI", True, "SERP"),
        ("Define machine learning", False, "LLM"),
        ("Current stock price of Tesla", True, "SERP"),
        ("Explain Python functions", False, "LLM"),
    ]
    
    print("Testing Question Routing:")
    print("=" * 60)
    
    for question, should_search, expected_route in test_cases:
        detected = should_use_search(question)
        actual_route = "SERP" if detected else "LLM"
        status = "PASS" if detected == should_search else "FAIL"
        
        print(f"\n{status}: {question}")
        print(f"   Expected: {expected_route}")
        print(f"   Actual: {actual_route}")
        print(f"   Detection: {detected}")

if __name__ == "__main__":
    test_routing()
