from fastapi import APIRouter

from app.schemas.common import ApiResponse
from app.schemas.model_version import ModelPublishResponse
from app.services.model_service import model_service

router = APIRouter()


@router.post("/{model_version_id}/publish", response_model=ApiResponse[ModelPublishResponse])
def publish_model(model_version_id: int) -> ApiResponse[ModelPublishResponse]:
    return ApiResponse.success(model_service.publish(model_version_id))
