# SurferScholar — MVP Codebase
Minimal MVP demonstrating core app structure:
- Backend: FastAPI (Python) with endpoints for chat, studypack generation, and uploads.
- Frontend: React (single-file App) that talks to the backend.
- Instructions:
  1. Backend:
     - Python 3.10+
     - pip install -r backend/requirements.txt
     - export OPENAI_API_KEY=your_key  # optional, or backend will stub responses
     - uvicorn backend.main:app --reload --port 8000
  2. Frontend:
     - cd frontend
     - npm install
     - npm start
The backend includes stubbed LLM code; you can plug in real provider APIs in backend/llm.py.
