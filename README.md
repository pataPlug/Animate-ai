# Animate

Animate is an AI image and video creation platform. This repository contains the web application, API, and foundations for independently developed Animate models.

## Layout
- frontend/ — React + Vite web application
- backend/ — FastAPI application and model-service API contracts
- models/ — architecture and inference integration documentation (weights are not stored in Git)
- training/ — future training pipelines, dataset manifests and evaluation tooling
- render.yaml — separate Render frontend and backend services

## Local development
Backend: `cd backend && pip install -r requirements.txt && uvicorn app.main:app --reload --port 8000`
Frontend: `cd frontend && npm install && npm run dev`
Set `VITE_API_HOST=localhost:8000` in frontend/.env.local for local API use.

## Generation status
The initial release provides the application shell and API contracts. Image/video generation is deliberately unavailable until a licensed model, model weights and GPU inference worker are configured. No fake generation jobs or sample outputs are returned.

## Deployment
The Render Blueprint provisions two separate services: animate-api (FastAPI) and animate-web (static frontend). It does not modify existing Render services. Review the Blueprint plan before applying it.

## Model ownership and licensing
Animate's goal is to develop and own its model architecture, training pipeline and model weights over time. Review commercial-use, redistribution and attribution terms for any initial open-source foundation and training data. Store large weights and datasets in dedicated artifact/object storage, not Git.
