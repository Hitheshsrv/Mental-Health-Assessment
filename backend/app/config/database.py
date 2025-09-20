import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(env_path)

# Database configurations
class DatabaseConfig:
    # Development configuration (SQLite)
    SQLITE_URL = "sqlite:///./mental_health.db"
    
    # Production configuration (PostgreSQL)
    POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")
    POSTGRES_SERVER = os.getenv("POSTGRES_SERVER", "localhost")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")
    POSTGRES_DB = os.getenv("POSTGRES_DB", "mental_health_analyzer")
    
    @classmethod
    def get_database_url(cls) -> str:
        """
        Get the database URL based on environment
        """
        if os.getenv("ENVIRONMENT") == "production":
            return (
                f"postgresql://{cls.POSTGRES_USER}:{cls.POSTGRES_PASSWORD}@"
                f"{cls.POSTGRES_SERVER}:{cls.POSTGRES_PORT}/{cls.POSTGRES_DB}"
            )
        return cls.SQLITE_URL

# Create example .env file if it doesn't exist
def create_env_example():
    env_example = """# Environment: development or production
ENVIRONMENT=development

# PostgreSQL Configuration
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_SERVER=localhost
POSTGRES_PORT=5432
POSTGRES_DB=mental_health_analyzer

# Security
SECRET_KEY=your-secret-key-for-production
"""
    
    env_example_path = Path(__file__).parent.parent / '.env.example'
    if not env_example_path.exists():
        with open(env_example_path, 'w') as f:
            f.write(env_example)

if __name__ == "__main__":
    create_env_example()