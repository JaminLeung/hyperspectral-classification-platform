from fastapi import APIRouter, HTTPException

from app.schemas.common import ApiResponse
from app.schemas.inference_task import InferenceResult, InferenceTaskCreate, InferenceTaskItem
from app.services.inference_service import inference_service

router = APIRouter()


@router.post("", response_model=ApiResponse[InferenceTaskItem])
def create_inference_task(payload: InferenceTaskCreate) -> ApiResponse[InferenceTaskItem]:
    return ApiResponse.success(inference_service.create(payload))


@router.get("", response_model=ApiResponse[list[InferenceTaskItem]])
def list_inference_tasks() -> ApiResponse[list[InferenceTaskItem]]:
    return ApiResponse.success(inference_service.list())


@router.get("/{task_id}", response_model=ApiResponse[InferenceTaskItem])
def get_inference_task(task_id: int) -> ApiResponse[InferenceTaskItem]:
    task = inference_service.get(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="inference task not found")
    return ApiResponse.success(task)


@router.get("/{task_id}/result", response_model=ApiResponse[InferenceResult])
def get_inference_result(task_id: int) -> ApiResponse[InferenceResult]:
    result = inference_service.get_result(task_id)
    if result is None:
        raise HTTPException(status_code=404, detail="inference result not found")
    return ApiResponse.success(result)
