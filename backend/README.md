# Backend

## 启动方式

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## 当前已实现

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
