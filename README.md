# Hyperspectral Classification Platform

A full-stack platform for hyperspectral image classification, integrating dataset management, sample management, model training, evaluation, inference, visualization, and Kubernetes deployment.

This project is designed for small-sample hyperspectral classification scenarios and aims to provide a reproducible engineering workflow for data processing, model experimentation, classification map generation, and system-level deployment.

## Overview

The platform is built around the full lifecycle of hyperspectral image classification:

- dataset management
- sample set management
- training task orchestration
- model version management
- inference task management
- classification accuracy analysis
- classification map visualization
- Kubernetes-ready deployment

It is especially suitable for few-shot hyperspectral scenarios such as `20 samples per class`, where reproducibility, experiment management, and deployment consistency are critical.

## Highlights

- Frontend and backend decoupled architecture
- Hyperspectral dataset and sample set management
- Training task orchestration and experiment tracking
- Model versioning and inference service management
- Classification accuracy analysis and classification map visualization
- Docker and Kubernetes deployment skeleton
- Designed for future integration with Kubeflow and KServe

## Tech Stack

### Frontend

- `Vue 3`
- `TypeScript`
- `Vite`
- `Element Plus`

### Backend

- `FastAPI`
- `Pydantic`
- local JSON store for MVP scaffold

### Planned Infrastructure

- `PostgreSQL`
- `Redis`
- `MinIO`
- `Kubeflow`
- `KServe`
- `Docker`
- `Kubernetes`

## Repository Structure

```text
.
├── backend/                # FastAPI backend scaffold
├── frontend/               # Vue 3 admin frontend scaffold
├── deploy/                 # Kubernetes deployment skeleton
├── docs/                   # Project design documents
└── README.md
```

## Documents

- `docs/01-总体技术方案.md`
- `docs/02-系统详细设计.md`
- `docs/03-数据库与接口设计.md`
- `docs/04-算法实验与验收方案.md`
- `docs/05-K8s部署设计.md`

## Current Status

This repository currently includes:

- project architecture and design documents
- database and API design draft
- backend API scaffold
- frontend admin scaffold
- Kubernetes deployment skeleton

## Backend API Scaffold

Currently available demo endpoints:

- `GET /health`
- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `POST /api/v1/datasets`
- `GET /api/v1/datasets`
- `POST /api/v1/sample-sets`
- `GET /api/v1/sample-sets`
- `POST /api/v1/train-tasks`
- `GET /api/v1/train-tasks`
- `POST /api/v1/model-versions/{id}/publish`
- `POST /api/v1/inference-tasks`
- `GET /api/v1/inference-tasks/{id}/result`

## Getting Started

### Run Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Backend URL:

- [http://localhost:8000/health](http://localhost:8000/health)

### Run Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

- [http://localhost:5173](http://localhost:5173)

## Roadmap

- [x] Project design and documentation
- [x] Backend scaffold
- [x] Frontend scaffold
- [x] Kubernetes deployment skeleton
- [ ] Dataset upload and metadata parsing
- [ ] Sample management workflow
- [ ] Training task creation form
- [ ] Model evaluation dashboard
- [ ] Classification map rendering
- [ ] Kubeflow pipeline integration
- [ ] KServe model serving integration
- [ ] PostgreSQL + Redis + MinIO persistence

## Recommended Repository Name

If you plan to publish this project on GitHub, the recommended repository name is:

`hyperspectral-classification-platform`

## License

You can add a license later based on your publishing preference, such as `MIT`, `Apache-2.0`, or a private internal license.
