import unittest
from app import create_app

class GroceryAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app.testing = True

    def test_home_page(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Grocery Price Analyzer', response.data)

    def test_analyze_empty(self):
        response = self.client.post('/analyze', data={'grocery_list': ''})
        self.assertIn(b'Please enter a grocery list', response.data)

    def test_analyze_valid_list(self):
        grocery_list = "Milk\nEggs\nBread"
        response = self.client.post('/analyze', data={'grocery_list': grocery_list})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Analysis Results', response.data)
        # Check if items are in the response
        self.assertIn(b'Milk', response.data)
        self.assertIn(b'Eggs', response.data)
        self.assertIn(b'Bread', response.data)
        # Check for store names
        self.assertIn(b'Store A', response.data)
        self.assertIn(b'Store B', response.data)
        self.assertIn(b'Store C', response.data)

if __name__ == '__main__':
    unittest.main()
