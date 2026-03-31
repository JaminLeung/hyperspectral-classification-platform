from fastapi import APIRouter, HTTPException

from app.schemas.common import ApiResponse
from app.schemas.train_task import TrainTaskCreate, TrainTaskItem
from app.services.train_task_service import train_task_service

router = APIRouter()


@router.post("", response_model=ApiResponse[TrainTaskItem])
def create_train_task(payload: TrainTaskCreate) -> ApiResponse[TrainTaskItem]:
    return ApiResponse.success(train_task_service.create(payload))


@router.get("", response_model=ApiResponse[list[TrainTaskItem]])
def list_train_tasks() -> ApiResponse[list[TrainTaskItem]]:
    return ApiResponse.success(train_task_service.list())


@router.get("/{task_id}", response_model=ApiResponse[TrainTaskItem])
def get_train_task(task_id: int) -> ApiResponse[TrainTaskItem]:
    task = train_task_service.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="train task not found")
    return ApiResponse.success(task)
