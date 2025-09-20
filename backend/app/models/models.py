from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    analyses = relationship("Analysis", back_populates="user")

class Analysis(Base):
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    text_data = Column(Text)
    analysis_date = Column(DateTime, default=datetime.utcnow)
    sentiment_scores = Column(JSON)
    emotion_scores = Column(JSON)
    linguistic_features = Column(JSON)
    behavioral_patterns = Column(JSON)
    risk_indicators = Column(JSON)
    
    user = relationship("User", back_populates="analyses")

class TextSample(Base):
    __tablename__ = "text_samples"
    
    id = Column(Integer, primary_key=True, index=True)
    analysis_id = Column(Integer, ForeignKey("analyses.id"))
    text_content = Column(Text)
    source_type = Column(String)  # e.g., "tweet", "reddit_post", "comment"
    timestamp = Column(DateTime)
    processed_features = Column(JSON)

class ModelMetrics(Base):
    __tablename__ = "model_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    model_name = Column(String)
    model_version = Column(String)
    accuracy = Column(Float)
    precision = Column(Float)
    recall = Column(Float)
    f1_score = Column(Float)
    training_date = Column(DateTime, default=datetime.utcnow)
    parameters = Column(JSON)