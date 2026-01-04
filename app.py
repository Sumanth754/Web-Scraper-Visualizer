from flask import Flask, render_template, jsonify
import requests
from bs4 import BeautifulSoup
import re
from collections import Counter

app = Flask(__name__)

# Common English stop words
STOP_WORDS = set([
    "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", "any", "are", "aren't", "as", "at",
    "be", "because", "been", "before", "being", "below", "between", "both", "but", "by", "can't", "cannot", "could",
    "couldn't", "did", "didn't", "do", "does", "doesn't", "doing", "don't", "down", "during", "each", "few", "for",
    "from", "further", "had", "hadn't", "has", "hasn't", "have", "haven't", "having", "he", "he'd", "he'll", "he's",
    "her", "here", "here's", "hers", "herself", "him", "himself", "his", "how", "how's", "i", "i'd", "i'll", "i'm",
    "i've", "if", "in", "into", "is", "isn't", "it", "it's", "its", "itself", "let's", "me", "more", "most", "mustn't",
    "my", "myself", "no", "nor", "not", "of", "off", "on", "once", "only", "or", "other", "ought", "our", "ours",
    "ourselves", "out", "over", "own", "same", "shan't", "she", "she'd", "she'll", "she's", "should", "shouldn't",
    "so", "some", "such", "than", "that", "that's", "the", "their", "theirs", "them", "themselves", "then", "there",
    "there's", "these", "they", "they'd", "they'll", "they're", "they've", "this", "those", "through", "to", "too",
    "under", "until", "up", "very", "was", "wasn't", "we", "we'd", "we'll", "we're", "we've", "were", "weren't",
    "what", "what's", "when", "when's", "where", "where's", "which", "while", "who", "who's", "whom", "why", "why's",
    "with", "won't", "would", "wouldn't", "you", "you'd", "you'll", "you're", "you've", "your", "yours", "yourself",
    "yourselves", "bbc", "news", "says"
])

def scrape_bbc_news():
    """Scrapes top headlines from the BBC News homepage."""
    url = "https://www.bbc.com/news"
    try:
        response = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
        response.raise_for_status()  # Raise an exception for bad status codes
    except requests.RequestException as e:
        print(f"Error fetching URL: {e}")
        return []

    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find all h3 tags with a specific class often used for headlines
    # This selector might need updating if BBC changes their site structure.
    headlines = soup.find_all('h3', class_=re.compile(r'gs-c-promo-heading'))
    
    headline_texts = [h.get_text(strip=True) for h in headlines]
    return headline_texts

@app.route('/')
def index():
    """Renders the main HTML page."""
    return render_template('index.html')

@app.route('/api/scrape')
def api_scrape():
    """API endpoint to trigger scraping and return word frequency."""
    headlines = scrape_bbc_news()
    if not headlines:
        return jsonify({"error": "Could not scrape headlines."}), 500

    # Process headlines to count word frequency
    words = []
    for title in headlines:
        # Remove punctuation, convert to lowercase, and split into words
        cleaned_title = re.sub(r'[^\w\s]', '', title).lower()
        words.extend(cleaned_title.split())

    # Filter out stop words
    filtered_words = [word for word in words if word not in STOP_WORDS and not word.isdigit()]
    
    # Count the frequency of the remaining words
    word_counts = Counter(filtered_words)
    
    # Get the 15 most common words
    most_common = dict(word_counts.most_common(15))
    
    return jsonify(most_common)

if __name__ == '__main__':
    app.run(debug=True)
