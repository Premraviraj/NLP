# NLP Learning Platform

A web-based NLP application featuring:
- **Sentiment Analysis**: Classify movie reviews as positive or negative
- **Grammar Checker**: Detect and correct grammatical errors in text

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. (Optional) Download spaCy model for enhanced grammar checking:
```bash
python -m spacy download en_core_web_sm
```

3. Run the application:
```bash
python app.py
```

4. Open browser at `http://localhost:5000`

## Features

### Sentiment Analysis (5 Marks)
- Classifies movie reviews as positive/negative using ML
- Shows confidence scores
- Highlights positive/negative keywords
- Sample reviews to test with
- Uses TF-IDF + Naive Bayes classifier

### Grammar Checker (5 Marks)
- Detects common grammatical errors:
  - Subject-verb agreement (she don't → she doesn't)
  - Plural/singular verb forms (students was → students were)
  - Pronoun order (me and my friend → my friend and I)
  - Capitalization (days of week, sentence starts)
- Provides corrections and suggestions
- Sample sentences with errors included

## Technologies
- Flask (Backend)
- scikit-learn (Machine Learning)
- spaCy (NLP - optional)
- Vanilla JavaScript (Frontend)
- CSS3 (Styling)
