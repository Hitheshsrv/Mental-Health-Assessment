import re
from typing import List, Dict, Any
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import spacy

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')

class TextPreprocessor:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        try:
            self.nlp = spacy.load('en_core_web_sm')
        except OSError:
            spacy.cli.download('en_core_web_sm')
            self.nlp = spacy.load('en_core_web_sm')

    def clean_text(self, text: str) -> str:
        """
        Clean and normalize text data
        """
        # Convert to lowercase
        text = text.lower()
        
        # Remove URLs
        text = re.sub(r'http\S+|www\S+|https\S+', '', text)
        
        # Remove user mentions (@username)
        text = re.sub(r'@\w+', '', text)
        
        # Remove hashtags but keep the text
        text = re.sub(r'#', '', text)
        
        # Remove special characters and numbers
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        return text

    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into words
        """
        return word_tokenize(text)

    def remove_stopwords(self, tokens: List[str]) -> List[str]:
        """
        Remove stopwords from tokenized text
        """
        return [token for token in tokens if token not in self.stop_words]

    def lemmatize(self, tokens: List[str]) -> List[str]:
        """
        Lemmatize tokens
        """
        return [self.lemmatizer.lemmatize(token) for token in tokens]

    def get_linguistic_features(self, text: str) -> Dict[str, Any]:
        """
        Extract linguistic features using spaCy
        """
        doc = self.nlp(text)
        
        return {
            'sentence_count': len(list(doc.sents)),
            'word_count': len([token for token in doc if not token.is_punct]),
            'avg_word_length': sum(len(token.text) for token in doc if not token.is_punct) / len([token for token in doc if not token.is_punct]) if len([token for token in doc if not token.is_punct]) > 0 else 0,
            'pos_tags': dict(doc.count_by(spacy.attrs.POS)),
            'named_entities': [(ent.text, ent.label_) for ent in doc.ents],
            'dependency_tags': dict(doc.count_by(spacy.attrs.DEP))
        }

    def process(self, text: str) -> Dict[str, Any]:
        """
        Complete preprocessing pipeline
        """
        # Clean the text
        cleaned_text = self.clean_text(text)
        
        # Tokenize
        tokens = self.tokenize(cleaned_text)
        
        # Remove stopwords
        tokens_no_stop = self.remove_stopwords(tokens)
        
        # Lemmatize
        lemmatized_tokens = self.lemmatize(tokens_no_stop)
        
        # Get linguistic features
        linguistic_features = self.get_linguistic_features(text)
        
        return {
            'cleaned_text': cleaned_text,
            'tokens': tokens,
            'tokens_no_stop': tokens_no_stop,
            'lemmatized_tokens': lemmatized_tokens,
            'linguistic_features': linguistic_features
        }