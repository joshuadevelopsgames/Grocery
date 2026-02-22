from flask import Blueprint, render_template, request
from app.scraper import Scraper
from app.analyzer import Analyzer

main = Blueprint('main', __name__)

scraper = Scraper()
analyzer = Analyzer()

@main.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@main.route('/analyze', methods=['POST'])
def analyze():
    grocery_list_text = request.form.get('grocery_list')
    if not grocery_list_text:
        return render_template('index.html', error="Please enter a grocery list.")

    # Split by newlines and filter empty lines
    grocery_items = [item.strip() for item in grocery_list_text.split('\n') if item.strip()]

    if not grocery_items:
        return render_template('index.html', error="Please enter at least one item.")

    # Analyze the list
    results = analyzer.find_cheapest_store(grocery_items, scraper)

    return render_template('result.html', results=results, grocery_list=grocery_items)
