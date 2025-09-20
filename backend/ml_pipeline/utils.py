from typing import List, Dict, Any
import pandas as pd
import numpy as np
from datetime import datetime
import json
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

def load_data(file_path: Path) -> pd.DataFrame:
    """
    Load data from various file formats
    """
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
        
    if file_path.suffix == '.csv':
        return pd.read_csv(file_path)
    elif file_path.suffix == '.json':
        return pd.read_json(file_path)
    elif file_path.suffix == '.parquet':
        return pd.read_parquet(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_path.suffix}")

def save_processed_data(
    data: Dict[str, Any],
    output_path: Path,
    filename: str
) -> None:
    """
    Save processed data to file
    """
    output_path.mkdir(parents=True, exist_ok=True)
    file_path = output_path / f"{filename}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)
    
    logger.info(f"Saved processed data to {file_path}")

def augment_data(texts: List[str], labels: List[int] = None) -> tuple:
    """
    Augment text data using simple techniques
    """
    augmented_texts = []
    augmented_labels = []
    
    for i, text in enumerate(texts):
        # Original text
        augmented_texts.append(text)
        if labels:
            augmented_labels.append(labels[i])
            
        # Randomly remove some words
        words = text.split()
        if len(words) > 5:
            remove_idx = np.random.choice(
                len(words),
                size=int(len(words) * 0.1),
                replace=False
            )
            new_text = ' '.join([w for i, w in enumerate(words) if i not in remove_idx])
            augmented_texts.append(new_text)
            if labels:
                augmented_labels.append(labels[i])
    
    if labels:
        return augmented_texts, augmented_labels
    return augmented_texts

def validate_features(features: Dict[str, Any], required_fields: List[str]) -> bool:
    """
    Validate that all required fields are present in features
    """
    for field in required_fields:
        if field not in features:
            logger.error(f"Missing required field: {field}")
            return False
    return True

def calculate_statistics(predictions: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate statistics from a list of predictions
    """
    if not predictions:
        return {}
        
    stats = {
        'count': len(predictions),
        'predictions': {},
        'confidence_stats': {
            'mean': 0,
            'std': 0,
            'min': 0,
            'max': 0
        }
    }
    
    # Calculate prediction distribution
    pred_values = [p['prediction'] for p in predictions]
    unique_preds, counts = np.unique(pred_values, return_counts=True)
    stats['predictions'] = dict(zip(unique_preds.tolist(), counts.tolist()))
    
    # Calculate confidence statistics
    confidences = [max(p['probabilities']) for p in predictions]
    stats['confidence_stats'] = {
        'mean': float(np.mean(confidences)),
        'std': float(np.std(confidences)),
        'min': float(np.min(confidences)),
        'max': float(np.max(confidences))
    }
    
    return stats