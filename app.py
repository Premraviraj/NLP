from flask import Flask, render_template, request, jsonify
import pickle
import os
from sentiment_model import SentimentClassifier
from grammar_checker import GrammarChecker

app = Flask(__name__)

# Initialize models
sentiment_classifier = SentimentClassifier()
grammar_checker = GrammarChecker()

# Train sentiment model if not exists
if not os.path.exists('sentiment_model.pkl'):
    print("Training sentiment model...")
    sentiment_classifier.train()
    sentiment_classifier.save_model('sentiment_model.pkl')
else:
    sentiment_classifier.load_model('sentiment_model.pkl')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze_sentiment', methods=['POST'])
def analyze_sentiment():
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    prediction = sentiment_classifier.predict(text)
    confidence = sentiment_classifier.get_confidence(text)
    keywords = sentiment_classifier.get_keywords(text)
    
    return jsonify({
        'sentiment': prediction,
        'confidence': round(confidence * 100, 2),
        'keywords': keywords
    })

@app.route('/check_grammar', methods=['POST'])
def check_grammar():
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    
    errors = grammar_checker.check(text)
    corrected = grammar_checker.correct(text)
    
    return jsonify({
        'errors': errors,
        'corrected_text': corrected,
        'error_count': len(errors)
    })

@app.route('/get_sample_reviews', methods=['GET'])
def get_sample_reviews():
    return jsonify({
        'positive': [
            "This movie was absolutely fantastic! The acting was superb and the plot kept me engaged throughout.",
            "I loved every minute of it. Best film I've seen this year!",
            "Amazing cinematography and a heartwarming story. Highly recommended!"
        ],
        'negative': [
            "Terrible movie. The plot was confusing and the acting was wooden.",
            "I was bored throughout. Would not recommend to anyone.",
            "Waste of time and money. The worst film I've ever seen."
        ]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
