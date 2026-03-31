# Hyperspectral Classification Platform

A full-stack platform for hyperspectral image classification, integrating dataset management, sample management, model training, evaluation, inference, visualization, and Kubernetes deployment.

This project is designed for small-sample hyperspectral classification scenarios and aims to provide a reproducible engineering workflow for data processing, model experimentation, classification map generation, and system-level deployment.

## Architecture

```mermaid
flowchart LR
    A["Frontend Admin<br/>Vue 3 + TypeScript"] --> B["Backend API<br/>FastAPI"]
    B --> C["Metadata Store<br/>PostgreSQL"]
    B --> D["Cache / Task State<br/>Redis"]
    B --> E["Object Storage<br/>MinIO"]
    B --> F["Training Orchestration<br/>Kubeflow Pipelines"]
    F --> G["Training Jobs<br/>GPU / PyTorch"]
    F --> H["Hyperparameter Search<br/>Katib"]
    B --> I["Online Inference<br/>KServe"]
    I --> E
    A --> J["Visualization<br/>Classification Map / Metrics"]
    K["Monitoring<br/>Prometheus + Grafana + Loki"] --> B
    K --> G
    K --> I
```

The platform separates business management, model training, inference serving, and deployment concerns:

- the frontend focuses on task management and visualization
- the backend manages metadata, workflow coordination, and API delivery
- the ML layer handles training, hyperparameter tuning, and model serving
- the infrastructure layer provides storage, monitoring, and Kubernetes deployment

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

## Workflow

```mermaid
flowchart TD
    A["Upload hyperspectral dataset"] --> B["Create sample set"]
    B --> C["Configure training task"]
    C --> D["Run model training"]
    D --> E["Evaluate OA / AA / Kappa"]
    E --> F["Publish model version"]
    F --> G["Run inference task"]
    G --> H["Generate classification map"]
    H --> I["Visualize results and export report"]
```

### End-to-End Process

1. Prepare hyperspectral scenes and metadata
2. Organize categories and sample sets
3. Launch training experiments with fixed parameters and reproducible records
4. Compare model metrics and keep the best version
5. Publish the model for inference
6. Generate classification maps and visualize them in the admin console

## Core Modules

| Module | Description |
| --- | --- |
| Dataset Management | Register hyperspectral scenes, metadata, bands, and preview assets |
| Sample Set Management | Manage class schema, train/val/test splits, and few-shot sample versions |
| Training Center | Create training tasks, monitor status, and track experiment results |
| Model Center | Maintain model versions, publish records, and serving endpoints |
| Inference Center | Run offline inference tasks and manage classification outputs |
| Visualization Center | Display classification maps, legends, and accuracy metrics |
| Deployment Layer | Provide Docker and Kubernetes deployment capability |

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

## Visualized Project Layout

```mermaid
flowchart TD
    A["Repository Root"] --> B["backend/"]
    A --> C["frontend/"]
    A --> D["deploy/"]
    A --> E["docs/"]
    B --> B1["FastAPI app"]
    B --> B2["schemas / services / storage"]
    C --> C1["Vue admin views"]
    C --> C2["router / api / styles"]
    D --> D1["K8s manifests"]
    D --> D2["future Helm / Kubeflow / KServe"]
    E --> E1["architecture docs"]
    E --> E2["algorithm / API / deployment docs"]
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

## Current UI Scope

The current frontend scaffold already includes these pages:

- dashboard overview
- dataset management
- training task list
- inference task list
- classification map visualization placeholder

The current backend scaffold already includes:

- health check endpoint
- authentication demo API
- dataset APIs
- sample set APIs
- training task APIs
- model publish API
- inference task APIs

## Screenshots Plan

Recommended screenshots to add after the next iteration:

- dashboard overview page
- dataset list page
- training task page
- classification map page
- Kubernetes deployment architecture diagram

You can place future screenshots in a directory such as `docs/assets/` and reference them from this README.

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
