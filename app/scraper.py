import random

class Scraper:
    def __init__(self):
        # Mock data for demonstration purposes
        self.mock_db = {
            "milk": {
                "Store A": {"price": 3.99, "unit": "1 gallon"},
                "Store B": {"price": 3.49, "unit": "1 gallon"},
                "Store C": {"price": 4.29, "unit": "1 gallon"}
            },
            "eggs": {
                "Store A": {"price": 2.99, "unit": "1 dozen"},
                "Store B": {"price": 3.29, "unit": "1 dozen"},
                "Store C": {"price": 2.50, "unit": "1 dozen"}
            },
            "bread": {
                "Store A": {"price": 2.50, "unit": "loaf"},
                "Store B": {"price": 2.00, "unit": "loaf"},
                "Store C": {"price": 2.75, "unit": "loaf"}
            },
            "bananas": {
                "Store A": {"price": 0.59, "unit": "lb"},
                "Store B": {"price": 0.69, "unit": "lb"},
                "Store C": {"price": 0.49, "unit": "lb"}
            },
            "chicken": {
                "Store A": {"price": 5.99, "unit": "lb"},
                "Store B": {"price": 6.49, "unit": "lb"},
                "Store C": {"price": 5.49, "unit": "lb"}
            }
        }

    def search_products(self, query):
        """
        Simulate searching for products across multiple stores.
         In a real implementation, this would use `requests` and `BeautifulSoup`
         or `selenium` to scrape actual websites.
        """
        query = query.lower().strip()
        results = {}

        # Simple keyword matching for mock data
        for item, prices in self.mock_db.items():
            if item in query or query in item:
                results[item] = prices

        # If not found, generate random prices to simulate finding something
        if not results:
            results[query] = {
                "Store A": {"price": round(random.uniform(2.0, 10.0), 2), "unit": "each"},
                "Store B": {"price": round(random.uniform(2.0, 10.0), 2), "unit": "each"},
                "Store C": {"price": round(random.uniform(2.0, 10.0), 2), "unit": "each"}
            }

        return results
