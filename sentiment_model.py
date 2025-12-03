from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
import pickle
import numpy as np

class SentimentClassifier:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.positive_keywords = ['good', 'great', 'excellent', 'amazing', 'wonderful', 
                                 'fantastic', 'love', 'best', 'perfect', 'brilliant']
        self.negative_keywords = ['bad', 'terrible', 'awful', 'horrible', 'worst', 
                                 'boring', 'waste', 'disappointing', 'poor', 'hate']
    
    def train(self):
        # Training data - movie reviews
        training_data = [
            # Positive reviews
            "This movie was absolutely fantastic! The acting was superb.",
            "I loved every minute of it. Best film I've seen this year!",
            "Amazing cinematography and a heartwarming story.",
            "Brilliant performances by all actors. Highly recommended!",
            "A masterpiece! The director did an excellent job.",
            "Wonderful movie with great plot twists.",
            "Perfect blend of action and emotion.",
            "Outstanding film that exceeded my expectations.",
            "Incredible story that kept me engaged throughout.",
            "Superb acting and beautiful visuals.",
            "This is one of the best movies I have ever watched.",
            "Excellent screenplay and direction.",
            "Loved the characters and the storyline.",
            "A must-watch film with amazing performances.",
            "Great movie with a powerful message.",
            # Negative reviews
            "Terrible movie. The plot was confusing and boring.",
            "I was bored throughout. Would not recommend.",
            "Waste of time and money. The worst film ever.",
            "Awful acting and a predictable storyline.",
            "Horrible movie with no redeeming qualities.",
            "Disappointing film that failed to deliver.",
            "Poor direction and weak script.",
            "The worst movie I've seen in years.",
            "Boring and uninspiring. Complete waste.",
            "Bad acting and terrible dialogue.",
            "I hated every moment of this film.",
            "Poorly executed with no entertainment value.",
            "Dreadful movie with a nonsensical plot.",
            "Terrible waste of talented actors.",
            "Awful film that I regret watching."
        ]
        
        labels = [1] * 15 + [0] * 15  # 1 for positive, 0 for negative
        
        # Create pipeline
        self.vectorizer = TfidfVectorizer(max_features=100, ngram_range=(1, 2))
        self.model = Pipeline([
            ('tfidf', self.vectorizer),
            ('clf', MultinomialNB())
        ])
        
        self.model.fit(training_data, labels)
    
    def predict(self, text):
        if self.model is None:
            raise ValueError("Model not trained")
        prediction = self.model.predict([text])[0]
        return 'positive' if prediction == 1 else 'negative'
    
    def get_confidence(self, text):
        if self.model is None:
            raise ValueError("Model not trained")
        proba = self.model.predict_proba([text])[0]
        return max(proba)
    
    def get_keywords(self, text):
        text_lower = text.lower()
        found_positive = [word for word in self.positive_keywords if word in text_lower]
        found_negative = [word for word in self.negative_keywords if word in text_lower]
        
        return {
            'positive': found_positive,
            'negative': found_negative
        }
    
    def save_model(self, filename):
        with open(filename, 'wb') as f:
            pickle.dump(self.model, f)
    
    def load_model(self, filename):
        with open(filename, 'rb') as f:
            self.model = pickle.load(f)
