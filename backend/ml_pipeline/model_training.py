from typing import Dict, List, Any, Tuple
import numpy as np
from sklearn.model_selection import train_test_split, cross_validate
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report, confusion_matrix
import joblib
from pathlib import Path
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MentalHealthModel:
    def __init__(self, model_dir: Path):
        self.model_dir = model_dir
        self.model_dir.mkdir(parents=True, exist_ok=True)
        
        # Initialize models
        self.models = {
            'random_forest': Pipeline([
                ('scaler', StandardScaler()),
                ('classifier', RandomForestClassifier(
                    n_estimators=100,
                    class_weight='balanced',
                    random_state=42
                ))
            ]),
            'svm': Pipeline([
                ('scaler', StandardScaler()),
                ('classifier', SVC(
                    kernel='rbf',
                    class_weight='balanced',
                    probability=True,
                    random_state=42
                ))
            ])
        }
        
        self.feature_columns = None
        self.trained_models = {}
        self.model_metrics = {}

    def prepare_features(self, features_list: List[Dict[str, Any]]) -> np.ndarray:
        """
        Convert feature dictionaries to a numpy array
        """
        # Extract all possible feature names if not already done
        if self.feature_columns is None:
            self.feature_columns = self._get_feature_columns(features_list[0])
        
        # Convert features to array
        X = np.zeros((len(features_list), len(self.feature_columns)))
        for i, features in enumerate(features_list):
            for j, col in enumerate(self.feature_columns):
                value = self._get_nested_value(features, col)
                X[i, j] = float(value) if value is not None else 0.0
                
        return X

    def _get_feature_columns(self, features: Dict) -> List[str]:
        """
        Extract all possible feature column names from a feature dictionary
        """
        columns = []
        
        def extract_features(d: Dict, prefix: str = ''):
            for key, value in d.items():
                if isinstance(value, dict):
                    extract_features(value, f"{prefix}{key}_")
                elif isinstance(value, (int, float)):
                    columns.append(f"{prefix}{key}")
        
        extract_features(features)
        return sorted(columns)

    def _get_nested_value(self, d: Dict, key_path: str) -> Any:
        """
        Get value from nested dictionary using dot notation
        """
        keys = key_path.split('_')
        value = d
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return None
        return value if isinstance(value, (int, float)) else None

    def train(
        self,
        features_list: List[Dict[str, Any]],
        labels: List[int],
        model_name: str = 'random_forest'
    ) -> Dict[str, Any]:
        """
        Train the specified model
        """
        if model_name not in self.models:
            raise ValueError(f"Model {model_name} not found")
        
        # Prepare features
        X = self.prepare_features(features_list)
        y = np.array(labels)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Train model
        model = self.models[model_name]
        model.fit(X_train, y_train)
        
        # Evaluate
        metrics = self._evaluate_model(model, X_test, y_test)
        
        # Save model
        self._save_model(model, model_name, metrics)
        
        return metrics

    def _evaluate_model(
        self,
        model: Pipeline,
        X_test: np.ndarray,
        y_test: np.ndarray
    ) -> Dict[str, Any]:
        """
        Evaluate model performance
        """
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Get classification report
        report = classification_report(y_test, y_pred, output_dict=True)
        
        # Get confusion matrix
        conf_matrix = confusion_matrix(y_test, y_pred)
        
        # Calculate cross-validation scores
        cv_scores = cross_validate(
            model,
            X_test,
            y_test,
            cv=5,
            scoring=['accuracy', 'precision_macro', 'recall_macro', 'f1_macro']
        )
        
        metrics = {
            'classification_report': report,
            'confusion_matrix': conf_matrix.tolist(),
            'cross_validation': {
                'accuracy': cv_scores['test_accuracy'].mean(),
                'precision': cv_scores['test_precision_macro'].mean(),
                'recall': cv_scores['test_recall_macro'].mean(),
                'f1': cv_scores['test_f1_macro'].mean()
            }
        }
        
        return metrics

    def _save_model(
        self,
        model: Pipeline,
        model_name: str,
        metrics: Dict[str, Any]
    ) -> None:
        """
        Save model and its metrics
        """
        # Save model
        model_path = self.model_dir / f"{model_name}.joblib"
        joblib.dump(model, model_path)
        
        # Save metrics
        metrics_path = self.model_dir / f"{model_name}_metrics.json"
        with open(metrics_path, 'w') as f:
            json.dump(metrics, f, indent=2)
            
        # Update instance variables
        self.trained_models[model_name] = model
        self.model_metrics[model_name] = metrics
        
        logger.info(f"Model {model_name} saved successfully")

    def predict(
        self,
        features: Dict[str, Any],
        model_name: str = 'random_forest'
    ) -> Dict[str, Any]:
        """
        Make predictions using the specified model
        """
        if model_name not in self.trained_models:
            model_path = self.model_dir / f"{model_name}.joblib"
            if not model_path.exists():
                raise ValueError(f"Model {model_name} not found")
            self.trained_models[model_name] = joblib.load(model_path)
        
        # Prepare features
        X = self.prepare_features([features])
        
        # Get model
        model = self.trained_models[model_name]
        
        # Make prediction
        prediction = model.predict(X)[0]
        probabilities = model.predict_proba(X)[0]
        
        return {
            'prediction': int(prediction),
            'probabilities': probabilities.tolist()
        }