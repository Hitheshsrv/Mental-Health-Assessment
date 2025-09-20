from typing import List, Dict, Any
import numpy as np
from transformers import pipeline
from textblob import TextBlob
import datetime
from collections import Counter

class FeatureExtractor:
    def __init__(self):
        # Initialize sentiment analysis pipeline
        self.sentiment_pipeline = pipeline("sentiment-analysis")
        
        # Initialize zero-shot classification pipeline for emotion detection
        self.emotion_pipeline = pipeline("zero-shot-classification")
        
        # Emotion categories
        self.emotion_categories = [
            "joy", "sadness", "anger", "fear", "surprise", "disgust"
        ]
        
        # Mental health related keywords
        self.mental_health_indicators = {
            'depression': [
                'hopeless', 'worthless', 'tired', 'exhausted', 'empty',
                'sad', 'alone', 'depressed', 'miserable', 'numb'
            ],
            'anxiety': [
                'worried', 'nervous', 'anxious', 'panic', 'stress',
                'overwhelmed', 'fear', 'scared', 'tense', 'uneasy'
            ],
            'sleep': [
                'insomnia', 'sleep', 'tired', 'exhausted', 'restless',
                'awake', 'nightmare', 'dream', 'nap', 'fatigue'
            ],
            'social': [
                'alone', 'lonely', 'isolated', 'withdrawn', 'avoid',
                'social', 'people', 'friend', 'family', 'relationship'
            ]
        }

    def extract_sentiment(self, text: str) -> Dict[str, float]:
        """
        Extract sentiment scores using both transformers and TextBlob
        """
        # Transformer-based sentiment
        transformer_sentiment = self.sentiment_pipeline(text)[0]
        
        # TextBlob sentiment
        blob = TextBlob(text)
        textblob_sentiment = blob.sentiment
        
        return {
            'transformer_sentiment': {
                'label': transformer_sentiment['label'],
                'score': transformer_sentiment['score']
            },
            'textblob_sentiment': {
                'polarity': textblob_sentiment.polarity,
                'subjectivity': textblob_sentiment.subjectivity
            }
        }

    def extract_emotions(self, text: str) -> Dict[str, float]:
        """
        Extract emotion scores using zero-shot classification
        """
        results = self.emotion_pipeline(
            text,
            candidate_labels=self.emotion_categories,
            multi_label=True
        )
        
        # Create a dictionary of emotion scores
        emotion_scores = dict(zip(results['labels'], results['scores']))
        return emotion_scores

    def extract_mental_health_indicators(self, tokens: List[str]) -> Dict[str, float]:
        """
        Extract mental health related keyword frequencies
        """
        token_freq = Counter(tokens)
        
        indicators = {}
        for category, keywords in self.mental_health_indicators.items():
            # Calculate the frequency of keywords in this category
            category_score = sum(token_freq.get(keyword, 0) for keyword in keywords)
            # Normalize by text length
            indicators[category] = category_score / len(tokens) if tokens else 0
            
        return indicators

    def extract_linguistic_patterns(self, text: str, linguistic_features: Dict) -> Dict[str, Any]:
        """
        Extract linguistic patterns and characteristics
        """
        # Get sentence lengths
        sentences = TextBlob(text).sentences
        sentence_lengths = [len(str(sentence).split()) for sentence in sentences]
        
        # Calculate readability metrics
        words = text.split()
        chars = len(text)
        
        patterns = {
            'avg_sentence_length': np.mean(sentence_lengths) if sentence_lengths else 0,
            'sentence_length_variance': np.var(sentence_lengths) if sentence_lengths else 0,
            'avg_word_length': chars / len(words) if words else 0,
            'unique_words_ratio': len(set(words)) / len(words) if words else 0,
            'pos_distribution': linguistic_features.get('pos_tags', {}),
            'dependency_patterns': linguistic_features.get('dependency_tags', {})
        }
        
        return patterns

    def extract_temporal_patterns(self, timestamp: datetime.datetime) -> Dict[str, Any]:
        """
        Extract temporal patterns from the timestamp
        """
        return {
            'hour': timestamp.hour,
            'day_of_week': timestamp.weekday(),
            'weekend': timestamp.weekday() >= 5,
            'month': timestamp.month,
            'season': (timestamp.month % 12 + 3) // 3
        }

    def extract_all_features(
        self,
        text: str,
        tokens: List[str],
        linguistic_features: Dict,
        timestamp: datetime.datetime = None
    ) -> Dict[str, Any]:
        """
        Extract all features from the text
        """
        features = {
            'sentiment': self.extract_sentiment(text),
            'emotions': self.extract_emotions(text),
            'mental_health_indicators': self.extract_mental_health_indicators(tokens),
            'linguistic_patterns': self.extract_linguistic_patterns(text, linguistic_features)
        }
        
        if timestamp:
            features['temporal_patterns'] = self.extract_temporal_patterns(timestamp)
            
        return features