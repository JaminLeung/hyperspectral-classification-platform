from fastapi import APIRouter, HTTPException

from app.schemas.common import ApiResponse
from app.schemas.sample_set import SampleSetCreate, SampleSetItem
from app.services.sample_set_service import sample_set_service

router = APIRouter()


@router.post("", response_model=ApiResponse[SampleSetItem])
def create_sample_set(payload: SampleSetCreate) -> ApiResponse[SampleSetItem]:
    return ApiResponse.success(sample_set_service.create(payload))


@router.get("", response_model=ApiResponse[list[SampleSetItem]])
def list_sample_sets() -> ApiResponse[list[SampleSetItem]]:
    return ApiResponse.success(sample_set_service.list())


@router.get("/{sample_set_id}", response_model=ApiResponse[SampleSetItem])
def get_sample_set(sample_set_id: int) -> ApiResponse[SampleSetItem]:
    sample_set = sample_set_service.get(sample_set_id)
    if sample_set is None:
        raise HTTPException(status_code=404, detail="sample set not found")
    return ApiResponse.success(sample_set)
