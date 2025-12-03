let sampleReviews = {
    positive: [],
    negative: []
};

const grammarSamples = [
    "She don't like going to the store on weekends.",
    "The students was very excited about the field trip yesterday.",
    "Me and my friend goes to the park every sunday for playing cricket."
];

// Load sample reviews on page load
fetch('/get_sample_reviews')
    .then(response => response.json())
    .then(data => {
        sampleReviews = data;
    });

function switchTab(tab) {
    // Update tab buttons
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    event.target.classList.add('active');
    
    // Update tab content
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(tab + '-tab').classList.add('active');
}

function loadSample(type) {
    const reviews = sampleReviews[type];
    if (reviews && reviews.length > 0) {
        const randomReview = reviews[Math.floor(Math.random() * reviews.length)];
        document.getElementById('sentiment-input').value = randomReview;
    }
}

function loadGrammarSample(num) {
    document.getElementById('grammar-input').value = grammarSamples[num - 1];
}

async function analyzeSentiment() {
    const text = document.getElementById('sentiment-input').value.trim();
    
    if (!text) {
        alert('Please enter a movie review');
        return;
    }
    
    try {
        const response = await fetch('/analyze_sentiment', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        
        // Display results
        const resultBox = document.getElementById('sentiment-result');
        const sentimentLabel = document.getElementById('sentiment-label');
        const confidenceScore = document.getElementById('confidence-score');
        const positiveKeywords = document.getElementById('positive-keywords');
        const negativeKeywords = document.getElementById('negative-keywords');
        
        sentimentLabel.textContent = data.sentiment.toUpperCase();
        const badge = sentimentLabel.parentElement;
        badge.className = 'sentiment-badge ' + data.sentiment;
        
        // Add icon to badge
        const icon = badge.querySelector('.sentiment-icon');
        if (data.sentiment === 'positive') {
            icon.className = 'sentiment-icon fas fa-smile-beam';
        } else {
            icon.className = 'sentiment-icon fas fa-frown';
        }
        
        confidenceScore.textContent = data.confidence;
        
        // Display keywords
        positiveKeywords.innerHTML = data.keywords.positive.length > 0
            ? data.keywords.positive.map(k => `<span class="keyword positive">${k}</span>`).join('')
            : '<span style="color: #999;">None found</span>';
        
        negativeKeywords.innerHTML = data.keywords.negative.length > 0
            ? data.keywords.negative.map(k => `<span class="keyword negative">${k}</span>`).join('')
            : '<span style="color: #999;">None found</span>';
        
        resultBox.style.display = 'block';
        resultBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        
    } catch (error) {
        alert('Error analyzing sentiment: ' + error.message);
    }
}

async function checkGrammar() {
    const text = document.getElementById('grammar-input').value.trim();
    
    if (!text) {
        alert('Please enter text to check');
        return;
    }
    
    try {
        const response = await fetch('/check_grammar', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ text })
        });
        
        const data = await response.json();
        
        // Display results
        const resultBox = document.getElementById('grammar-result');
        const errorCount = document.getElementById('error-count');
        const correctedText = document.getElementById('corrected-text');
        const errorList = document.getElementById('error-list');
        
        errorCount.textContent = data.error_count;
        correctedText.textContent = data.corrected_text;
        
        // Display errors
        if (data.errors.length > 0) {
            errorList.innerHTML = data.errors.map(error => `
                <div class="error-item">
                    <div class="error-message">${error.message}</div>
                    <div class="error-context">"${error.context}"</div>
                    ${error.replacements.length > 0 
                        ? `<div class="error-suggestions">Suggestions: ${error.replacements.join(', ')}</div>`
                        : ''}
                </div>
            `).join('');
        } else {
            errorList.innerHTML = '<div style="color: #28a745; font-weight: bold;">✓ No errors found!</div>';
        }
        
        resultBox.style.display = 'block';
        resultBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        
    } catch (error) {
        alert('Error checking grammar: ' + error.message);
    }
}

// Allow Enter key to submit (with Ctrl/Cmd)
document.addEventListener('keydown', function(e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        const activeTab = document.querySelector('.tab-content.active');
        if (activeTab.id === 'sentiment-tab') {
            analyzeSentiment();
        } else {
            checkGrammar();
        }
    }
});
