# Mental Health Assessment Through Social Media Writing Patterns

A comprehensive web-based system that analyzes social media text data to identify patterns associated with mental health indicators. This is a research prototype for educational purposes only.

## Project Structure

```
mental-health-analyzer/
├── backend/               # FastAPI backend
│   ├── app/
│   │   ├── models/       # Database models
│   │   ├── routes/       # API endpoints
│   │   ├── utils/        # Utility functions
│   │   └── config/       # Configuration files
│   ├── ml_pipeline/      # Machine learning components
│   ├── data/             # Data storage
│   └── tests/            # Backend tests
├── frontend/             # React frontend
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── utils/        # Utility functions
│   │   └── styles/       # CSS and styling
├── notebooks/            # Jupyter notebooks for analysis
├── docs/                 # Documentation
├── scripts/              # Utility scripts
└── deployment/           # Deployment configurations
```

## Technologies Used

- **Backend**: Python FastAPI
- **Frontend**: React.js with TypeScript
- **ML/NLP**: scikit-learn, transformers, NLTK, spaCy
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Visualization**: Chart.js
- **Deployment**: Docker

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 16+
- Docker and Docker Compose
- Poetry (Python package manager)
- npm (Node package manager)

### Setup Development Environment

1. Clone the repository:
   ```bash
   git clone [repository-url]
   cd mental-health-analyzer
   ```

2. Backend setup:
   ```bash
   cd backend
   poetry install
   poetry shell
   ```

3. Frontend setup:
   ```bash
   cd frontend
   npm install
   ```

4. Start development servers:

   Backend:
   ```bash
   cd backend
   uvicorn app.main:app --reload
   ```

   Frontend:
   ```bash
   cd frontend
   npm start
   ```

   Using Docker:
   ```bash
   docker-compose up --build
   ```

## Development

- Backend API: http://localhost:8000
- Frontend: http://localhost:3000
- API Documentation: http://localhost:8000/docs

## Important Notes

This is a research prototype for educational purposes only. It should not be used for medical diagnosis or treatment decisions.

## License

[Your License Here]

## Contributors

[Your Name]

## Acknowledgments

[Your Acknowledgments]