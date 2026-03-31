from app.schemas.train_task import TrainTaskCreate, TrainTaskItem
from app.storage.json_store import store


class TrainTaskService:
    key = "train_tasks"

    def create(self, payload: TrainTaskCreate) -> TrainTaskItem:
        item = store.create(
            self.key,
            {
                **payload.model_dump(),
                "status": "SUCCEEDED",
                "oa": 0.9521,
                "aa": 0.9478,
                "kappa": 0.9412,
            },
        )
        return TrainTaskItem(**item)

    def list(self) -> list[TrainTaskItem]:
        return [TrainTaskItem(**item) for item in store.list(self.key)]

    def get(self, item_id: int) -> TrainTaskItem | None:
        item = store.get(self.key, item_id)
        return TrainTaskItem(**item) if item else None


train_task_service = TrainTaskService()
