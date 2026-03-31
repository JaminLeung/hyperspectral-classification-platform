from app.schemas.sample_set import SampleSetCreate, SampleSetItem
from app.storage.json_store import store


class SampleSetService:
    key = "sample_sets"

    def create(self, payload: SampleSetCreate) -> SampleSetItem:
        item = store.create(
            self.key,
            {
                **payload.model_dump(),
                "version_no": "v1",
                "status": "READY",
            },
        )
        return SampleSetItem(**item)

    def list(self) -> list[SampleSetItem]:
        return [SampleSetItem(**item) for item in store.list(self.key)]

    def get(self, item_id: int) -> SampleSetItem | None:
        item = store.get(self.key, item_id)
        return SampleSetItem(**item) if item else None


sample_set_service = SampleSetService()
