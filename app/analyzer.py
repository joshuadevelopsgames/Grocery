class Analyzer:
    def __init__(self):
        self.stores = [
            "Walmart", "Kroger", "Costco", "Publix", "Whole Foods",
            "Trader Joe's", "Aldi", "Target", "Safeway", "H-E-B"
        ]

    def find_cheapest_store(self, grocery_list, scraper):
        """
        Analyze the grocery list to find the cheapest store.

        Args:
            grocery_list (list): List of strings representing grocery items.
            scraper (Scraper): Instance of the Scraper class.

        Returns:
            dict: Analysis result containing total costs per store, cheapest store, and item details.
        """
        store_totals = {store: 0.0 for store in self.stores}
        item_details = []

        for item in grocery_list:
            if not item.strip():
                continue

            # Use scraper to get prices (mocked search)
            # In a real app, this would trigger multiple scrapes or database lookups
            search_results = scraper.search_products(item)

            # For simplicity, we take the first match or exact match from search results
            # The mocked scraper returns a dict where keys are item names
            # We'll use the item name that matches best or just the first one returned

            best_match = None
            if item.lower() in search_results:
                best_match = item.lower()
            elif search_results:
                best_match = list(search_results.keys())[0]

            if best_match:
                prices = search_results[best_match]
                item_entry = {
                    "item": item,
                    "matched_as": best_match,
                    "prices": prices
                }
                item_details.append(item_entry)

                for store, details in prices.items():
                    if store in store_totals:
                         store_totals[store] += details["price"]
            else:
                # Item not found (this shouldn't happen with the mock scraper's fallback)
                item_details.append({
                    "item": item,
                    "matched_as": "Not Found",
                    "prices": {store: {"price": 0, "unit": "N/A"} for store in self.stores}
                })

        # Determine cheapest store
        cheapest_store = min(store_totals, key=store_totals.get)
        cheapest_total = store_totals[cheapest_store]

        return {
            "store_totals": {k: round(v, 2) for k, v in store_totals.items()},
            "cheapest_store": cheapest_store,
            "cheapest_total": round(cheapest_total, 2),
            "details": item_details
        }
