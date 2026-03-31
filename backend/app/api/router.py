from fastapi import APIRouter

from app.api.v1.endpoints import auth, datasets, inference_tasks, model_versions, sample_sets, train_tasks

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(datasets.router, prefix="/datasets", tags=["datasets"])
api_router.include_router(sample_sets.router, prefix="/sample-sets", tags=["sample-sets"])
api_router.include_router(train_tasks.router, prefix="/train-tasks", tags=["train-tasks"])
api_router.include_router(model_versions.router, prefix="/model-versions", tags=["model-versions"])
api_router.include_router(inference_tasks.router, prefix="/inference-tasks", tags=["inference-tasks"])
