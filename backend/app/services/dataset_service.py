from app.schemas.dataset import DatasetCreate, DatasetItem
from app.storage.json_store import store


class DatasetService:
    key = "datasets"

    def create(self, payload: DatasetCreate) -> DatasetItem:
        item = store.create(self.key, {**payload.model_dump(), "status": "READY"})
        return DatasetItem(**item)

    def list(self) -> list[DatasetItem]:
        return [DatasetItem(**item) for item in store.list(self.key)]

    def get(self, item_id: int) -> DatasetItem | None:
        item = store.get(self.key, item_id)
        return DatasetItem(**item) if item else None


dataset_service = DatasetService()
