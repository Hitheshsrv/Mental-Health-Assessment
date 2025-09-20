from sqlalchemy import create_engine
from app.models.models import Base
from app.models.database import get_db
from app.config.settings import get_settings

def init_db():
    settings = get_settings()
    
    # Create database engine
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False} if settings.DATABASE_URL.startswith("sqlite") else {}
    )
    
    # Create all tables
    Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully")