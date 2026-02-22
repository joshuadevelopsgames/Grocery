import random

class Scraper:
    def __init__(self):
        # Mock data for demonstration purposes
        self.stores = [
            "Walmart", "Kroger", "Costco", "Publix", "Whole Foods",
            "Trader Joe's", "Aldi", "Target", "Safeway", "H-E-B"
        ]

        self.mock_db = {
            "milk": {
                "Walmart": {"price": 3.48, "unit": "1 gallon"},
                "Kroger": {"price": 3.79, "unit": "1 gallon"},
                "Costco": {"price": 3.29, "unit": "1 gallon"},
                "Publix": {"price": 4.19, "unit": "1 gallon"},
                "Whole Foods": {"price": 5.99, "unit": "1 gallon"},
                "Trader Joe's": {"price": 3.69, "unit": "1 gallon"},
                "Aldi": {"price": 3.25, "unit": "1 gallon"},
                "Target": {"price": 3.59, "unit": "1 gallon"},
                "Safeway": {"price": 3.99, "unit": "1 gallon"},
                "H-E-B": {"price": 3.49, "unit": "1 gallon"}
            },
            "eggs": {
                "Walmart": {"price": 2.48, "unit": "1 dozen"},
                "Kroger": {"price": 2.79, "unit": "1 dozen"},
                "Costco": {"price": 2.29, "unit": "1 dozen"},
                "Publix": {"price": 3.19, "unit": "1 dozen"},
                "Whole Foods": {"price": 4.49, "unit": "1 dozen"},
                "Trader Joe's": {"price": 2.99, "unit": "1 dozen"},
                "Aldi": {"price": 2.25, "unit": "1 dozen"},
                "Target": {"price": 2.69, "unit": "1 dozen"},
                "Safeway": {"price": 3.09, "unit": "1 dozen"},
                "H-E-B": {"price": 2.59, "unit": "1 dozen"}
            },
            "bread": {
                "Walmart": {"price": 1.48, "unit": "loaf"},
                "Kroger": {"price": 1.79, "unit": "loaf"},
                "Costco": {"price": 5.99, "unit": "2 loaves"},
                "Publix": {"price": 2.50, "unit": "loaf"},
                "Whole Foods": {"price": 3.99, "unit": "loaf"},
                "Trader Joe's": {"price": 2.99, "unit": "loaf"},
                "Aldi": {"price": 1.29, "unit": "loaf"},
                "Target": {"price": 2.19, "unit": "loaf"},
                "Safeway": {"price": 2.49, "unit": "loaf"},
                "H-E-B": {"price": 1.99, "unit": "loaf"}
            },
            "bananas": {
                "Walmart": {"price": 0.58, "unit": "lb"},
                "Kroger": {"price": 0.59, "unit": "lb"},
                "Costco": {"price": 1.59, "unit": "3 lb"},
                "Publix": {"price": 0.69, "unit": "lb"},
                "Whole Foods": {"price": 0.79, "unit": "lb"},
                "Trader Joe's": {"price": 0.19, "unit": "each"},
                "Aldi": {"price": 0.44, "unit": "lb"},
                "Target": {"price": 0.65, "unit": "lb"},
                "Safeway": {"price": 0.75, "unit": "lb"},
                "H-E-B": {"price": 0.49, "unit": "lb"}
            },
            "chicken": {
                "Walmart": {"price": 5.48, "unit": "lb"},
                "Kroger": {"price": 5.99, "unit": "lb"},
                "Costco": {"price": 4.99, "unit": "lb"},
                "Publix": {"price": 6.99, "unit": "lb"},
                "Whole Foods": {"price": 7.99, "unit": "lb"},
                "Trader Joe's": {"price": 6.49, "unit": "lb"},
                "Aldi": {"price": 5.29, "unit": "lb"},
                "Target": {"price": 6.29, "unit": "lb"},
                "Safeway": {"price": 6.49, "unit": "lb"},
                "H-E-B": {"price": 5.79, "unit": "lb"}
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
            mock_prices = {}
            for store in self.stores:
                # Randomize prices between 2.0 and 10.0 for items not found
                mock_prices[store] = {"price": round(random.uniform(2.0, 10.0), 2), "unit": "each"}

            results[query] = mock_prices

        return results
