from app.schemas.model_version import ModelPublishResponse


class ModelService:
    def publish(self, model_version_id: int) -> ModelPublishResponse:
        return ModelPublishResponse(
            model_version_id=model_version_id,
            service_name=f"hsi-model-{model_version_id}",
            endpoint_url=f"http://hsi-model-{model_version_id}.svc.cluster.local/predict",
            status="PUBLISHED",
        )


model_service = ModelService()
