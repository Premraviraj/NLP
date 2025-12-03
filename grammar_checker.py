import re
import spacy

class GrammarChecker:
    def __init__(self):
        try:
            self.nlp = spacy.load('en_core_web_sm')
        except:
            # If spacy model not found, use basic rules only
            self.nlp = None
        
        # Common grammar rules
        self.rules = [
            {
                'pattern': r'\b(don\'t|doesn\'t|didn\'t|wasn\'t|weren\'t|isn\'t|aren\'t)\b',
                'check': self._check_subject_verb,
                'name': 'Subject-Verb Agreement'
            },
            {
                'pattern': r'\b(me and|him and|her and)\b',
                'check': self._check_pronoun_order,
                'name': 'Pronoun Order'
            },
            {
                'pattern': r'\b(goes|go|went)\b',
                'check': self._check_verb_form,
                'name': 'Verb Form'
            },
            {
                'pattern': r'\b[a-z]',
                'check': self._check_capitalization,
                'name': 'Capitalization'
            }
        ]
    
    def check(self, text):
        errors = []
        sentences = text.split('.')
        
        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue
            
            # Check subject-verb agreement
            if re.search(r'\b(she|he|it)\s+(don\'t|doesn\'t)\b', sentence.lower()):
                errors.append({
                    'message': 'Subject-verb agreement error',
                    'context': sentence,
                    'replacements': [sentence.replace("don't", "doesn't")],
                    'rule': 'SUBJECT_VERB_AGREEMENT'
                })
            
            if re.search(r'\b(I|you|we|they)\s+doesn\'t\b', sentence.lower()):
                errors.append({
                    'message': 'Subject-verb agreement error',
                    'context': sentence,
                    'replacements': [sentence.replace("doesn't", "don't")],
                    'rule': 'SUBJECT_VERB_AGREEMENT'
                })
            
            # Check "was/were"
            if re.search(r'\b(students|they|we)\s+was\b', sentence.lower()):
                errors.append({
                    'message': 'Incorrect verb form - plural subject requires "were"',
                    'context': sentence,
                    'replacements': [re.sub(r'\bwas\b', 'were', sentence, flags=re.IGNORECASE)],
                    'rule': 'PLURAL_VERB'
                })
            
            if re.search(r'\b(he|she|it|student)\s+were\b', sentence.lower()):
                errors.append({
                    'message': 'Incorrect verb form - singular subject requires "was"',
                    'context': sentence,
                    'replacements': [re.sub(r'\bwere\b', 'was', sentence, flags=re.IGNORECASE)],
                    'rule': 'SINGULAR_VERB'
                })
            
            # Check pronoun order
            if re.search(r'\b(me and|him and|her and)\b', sentence.lower()):
                errors.append({
                    'message': 'Incorrect pronoun order - use "X and I/he/she"',
                    'context': sentence,
                    'replacements': [
                        sentence.replace('me and', 'X and I').replace('Me and', 'X and I'),
                        sentence.replace('him and', 'X and he').replace('Him and', 'X and he'),
                        sentence.replace('her and', 'X and she').replace('Her and', 'X and she')
                    ],
                    'rule': 'PRONOUN_ORDER'
                })
            
            # Check capitalization at start
            if sentence and sentence[0].islower():
                errors.append({
                    'message': 'Sentence should start with a capital letter',
                    'context': sentence,
                    'replacements': [sentence[0].upper() + sentence[1:]],
                    'rule': 'CAPITALIZATION'
                })
            
            # Check for days of week capitalization
            days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
            for day in days:
                if re.search(r'\b' + day + r'\b', sentence.lower()):
                    if day in sentence:
                        errors.append({
                            'message': f'Days of the week should be capitalized',
                            'context': sentence,
                            'replacements': [sentence.replace(day, day.capitalize())],
                            'rule': 'CAPITALIZATION_DAY'
                        })
        
        return errors
    
    def correct(self, text):
        corrected = text
        
        # Apply corrections
        corrected = re.sub(r'\b(she|he|it)\s+don\'t\b', r"\1 doesn't", corrected, flags=re.IGNORECASE)
        corrected = re.sub(r'\b(I|you|we|they)\s+doesn\'t\b', r"\1 don't", corrected, flags=re.IGNORECASE)
        corrected = re.sub(r'\b(students|they|we)\s+was\b', r'\1 were', corrected, flags=re.IGNORECASE)
        corrected = re.sub(r'\bme and\b', 'X and I', corrected, flags=re.IGNORECASE)
        corrected = re.sub(r'\bhim and\b', 'X and he', corrected, flags=re.IGNORECASE)
        corrected = re.sub(r'\bher and\b', 'X and she', corrected, flags=re.IGNORECASE)
        
        # Capitalize days
        days = ['monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday']
        for day in days:
            corrected = re.sub(r'\b' + day + r'\b', day.capitalize(), corrected, flags=re.IGNORECASE)
        
        # Capitalize first letter of sentences
        sentences = corrected.split('.')
        corrected_sentences = []
        for s in sentences:
            s = s.strip()
            if s:
                corrected_sentences.append(s[0].upper() + s[1:] if len(s) > 1 else s.upper())
        
        corrected = '. '.join(corrected_sentences)
        if text.endswith('.'):
            corrected += '.'
        
        return corrected
    
    def _check_subject_verb(self, text):
        return []
    
    def _check_pronoun_order(self, text):
        return []
    
    def _check_verb_form(self, text):
        return []
    
    def _check_capitalization(self, text):
        return []
