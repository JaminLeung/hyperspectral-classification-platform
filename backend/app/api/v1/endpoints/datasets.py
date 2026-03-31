from fastapi import APIRouter, HTTPException

from app.schemas.common import ApiResponse
from app.schemas.dataset import DatasetCreate, DatasetItem
from app.services.dataset_service import dataset_service

router = APIRouter()


@router.post("", response_model=ApiResponse[DatasetItem])
def create_dataset(payload: DatasetCreate) -> ApiResponse[DatasetItem]:
    return ApiResponse.success(dataset_service.create(payload))


@router.get("", response_model=ApiResponse[list[DatasetItem]])
def list_datasets() -> ApiResponse[list[DatasetItem]]:
    return ApiResponse.success(dataset_service.list())


@router.get("/{dataset_id}", response_model=ApiResponse[DatasetItem])
def get_dataset(dataset_id: int) -> ApiResponse[DatasetItem]:
    dataset = dataset_service.get(dataset_id)
    if dataset is None:
        raise HTTPException(status_code=404, detail="dataset not found")
    return ApiResponse.success(dataset)
