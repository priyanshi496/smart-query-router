# test_serp.py
from serp_tool import SerpTool, should_use_search, format_search_results

def test_search_detection():
    """Test if search triggers are detected correctly"""
    
    test_cases = [
        ("What is the weather today?", True),
        ("Search for latest news about AI", True),
        ("What's the current stock price of Apple?", True),
        ("What is 2+2?", False),
        ("Define machine learning", False),
        ("Recent developments in quantum computing", True),
        ("Hello, how are you?", False)
    ]
    
    print("Testing search detection:")
    for message, expected in test_cases:
        result = should_use_search(message)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status} '{message}' -> {result} (expected: {expected})")

def test_serp_tool():
    """Test the SERP tool functionality"""
    serp = SerpTool()
    
    # Test with a simple query
    print("\nTesting SERP tool with query: 'Python programming'")
    results = serp.search("Python programming", num_results=2)
    
    if "error" in results:
        print(f"Error: {results['error']}")
    else:
        print(f"Found {results['total_results']} results")
        formatted = format_search_results(results)
        print("Formatted results:")
        print(formatted[:500] + "..." if len(formatted) > 500 else formatted)

if __name__ == "__main__":
    test_search_detection()
    test_serp_tool()