## Day 15 – AI Student Assistant

Built an AI-powered application combining a RAG chatbot and an Iris ML prediction API using FastAPI.

### Features
- Chat with college documents using Gemini and RAG.
- Answers include source document names.
- Iris flower prediction with confidence score.
- SQLite chat history that persists after server restart.
- Browser-based chat interface.
- FastAPI endpoints: `/health`, `/chat`, `/predict`, `/history`.
- Automated tests: 4 passed.

### Run
```bash
python -m uvicorn main:app --reload --app-dir "Day 15" --port 8008