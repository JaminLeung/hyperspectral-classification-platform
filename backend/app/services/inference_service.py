from app.schemas.inference_task import InferenceResult, InferenceTaskCreate, InferenceTaskItem
from app.storage.json_store import store


class InferenceService:
    key = "inference_tasks"

    def create(self, payload: InferenceTaskCreate) -> InferenceTaskItem:
        item = store.create(
            self.key,
            {
                **payload.model_dump(),
                "status": "SUCCEEDED",
                "progress": 100.0,
            },
        )
        return InferenceTaskItem(**item)

    def list(self) -> list[InferenceTaskItem]:
        return [InferenceTaskItem(**item) for item in store.list(self.key)]

    def get(self, item_id: int) -> InferenceTaskItem | None:
        item = store.get(self.key, item_id)
        return InferenceTaskItem(**item) if item else None

    def get_result(self, item_id: int) -> InferenceResult | None:
        item = store.get(self.key, item_id)
        if item is None:
            return None
        return InferenceResult(
            inference_task_id=item_id,
            result_name=f"{item['task_name']}_result",
            preview_png_path="/static/demo/classification-preview.png",
            raster_path="/artifacts/demo/classification-result.tif",
            legend=[
                {"label": "水体", "color": "#1d4ed8"},
                {"label": "植被", "color": "#16a34a"},
                {"label": "裸地", "color": "#ca8a04"},
            ],
        )


inference_service = InferenceService()
