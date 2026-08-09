# AMYPO 2026 Assessment Evaluation MVP

This repository contains a full-stack assessment evaluation system for the AMYPO hackathon problem.

## What is included
- FastAPI backend with evaluation, rubric, question, and submission endpoints
- React + Vite frontend for instructor review and submission evaluation
- Local SQLite database and seeded demo data

## Run locally

### Backend
```bash
cd backend
python -m venv .venv --without-pip
.venv\Scripts\activate
pip install -r requirements.txt
deactivate
python main.py
```

open new terminal

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Production build
```bash
cd frontend
npm run build
```

## Deployment notes
- Set the frontend environment variable VITE_API_BASE_URL to your hosted backend URL when deploying the frontend separately.
- The backend can be hosted on Render, Railway, Fly.io, or any Python service that supports FastAPI.
