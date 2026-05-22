"""
Web Search Module for Mona AI
Handles web searches and online queries
"""

import webbrowser
from urllib.parse import quote_plus


class WebSearch:
    """Handles web search functionality"""
    
    def __init__(self):
        self.search_engines = {
            'google': 'https://www.google.com/search?q=',
            'bing': 'https://www.bing.com/search?q=',
            'duckduckgo': 'https://duckduckgo.com/?q=',
            'youtube': 'https://www.youtube.com/results?search_query=',
            'amazon': 'https://www.amazon.in/s?k=',
            'github': 'https://github.com/search?q=',
        }
        
        self.default_engine = 'google'
    
    def search(self, query, engine=None):
        """Perform a web search"""
        if engine is None:
            engine = self.default_engine
        
        if engine not in self.search_engines:
            engine = self.default_engine
        
        # Encode the query
        encoded_query = quote_plus(query)
        search_url = self.search_engines[engine] + encoded_query
        
        # Open in browser
        try:
            webbrowser.open(search_url)
            print(f"Searching '{query}' on {engine}")
            return True
        except Exception as e:
            print(f"Search error: {e}")
            return False
    
    def search_google(self, query):
        """Search on Google"""
        return self.search(query, 'google')
    
    def search_youtube(self, query):
        """Search on YouTube"""
        return self.search(query, 'youtube')
    
    def search_amazon(self, query):
        """Search on Amazon (for product searches)"""
        return self.search(query, 'amazon')
    
    def open_url(self, url):
        """Open a specific URL"""
        try:
            if not url.startswith('http'):
                url = 'https://' + url
            webbrowser.open(url)
            print(f"Opening: {url}")
            return True
        except Exception as e:
            print(f"URL open error: {e}")
            return False
    
    def search_best_products(self, product, max_price=None):
        """Search for best products with optional price filter"""
        if max_price:
            query = f"best {product} under {max_price}"
        else:
            query = f"best {product}"
        
        # Search on Google for reviews
        self.search_google(query)
        
        # Also open Amazon for shopping
        self.search_amazon(product)
        
        return {
            'success': True,
            'query': query,
            'message': f"Searching for best {product}" + (f" under {max_price}" if max_price else "")
        }
    
    def get_quick_answer(self, query):
        """Get quick answer (placeholder for future API integration)"""
        # This could be integrated with:
        # - Wolfram Alpha API
        # - Google Custom Search API
        # - DuckDuckGo API
        
        # For now, just do a regular search
        return self.search_google(query)


# Test the web search module
if __name__ == "__main__":
    search = WebSearch()
    
    print("\n=== Testing Mona Web Search ===\n")
    
    # Test basic search
    print("Testing Google search...")
    # search.search_google("Python programming")  # Uncomment to test
    
    # Test product search
    print("\nTesting product search...")
    result = search.search_best_products("gaming mouse", "₹5000")
    print(f"Result: {result['message']}")
    
    # Test YouTube search
    print("\nTesting YouTube search...")
    # search.search_youtube("Python tutorial")  # Uncomment to test
    
    print("\n=== Test Complete ===\n")
