import json
from pathlib import Path
from typing import Any

from app.core.config import settings


class JsonStore:
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            self._write(
                {
                    "datasets": [
                        {
                            "id": 1,
                            "project_id": 1,
                            "dataset_name": "鱼塘高光谱场景 A",
                            "scene_name": "示范区一号塘",
                            "sensor_type": "GaiaSky-Mock",
                            "acquisition_date": "2026-03-31",
                            "band_count": 256,
                            "width": 512,
                            "height": 512,
                            "spatial_resolution": 0.5,
                            "storage_path": "/datasets/demo-scene-a",
                            "status": "READY",
                        }
                    ],
                    "sample_sets": [
                        {
                            "id": 1,
                            "project_id": 1,
                            "dataset_id": 1,
                            "schema_name": "默认地物类别",
                            "sample_set_name": "20样本每类基线样本集",
                            "train_per_class": 20,
                            "val_per_class": 5,
                            "sample_count": 125,
                            "version_no": "v1",
                            "status": "READY",
                        }
                    ],
                    "train_tasks": [
                        {
                            "id": 1,
                            "project_id": 1,
                            "dataset_id": 1,
                            "sample_set_id": 1,
                            "task_name": "sst_ssl_finetune_v1",
                            "model_family": "TRANSFORMER",
                            "model_name": "SpectralSpatialTransformer",
                            "train_mode": "SSL_FINETUNE",
                            "params": {
                                "patch_size": 11,
                                "epochs": 200,
                                "learning_rate": 0.0003,
                            },
                            "resource_spec": {"gpu": 1, "cpu": 8, "memory": "32Gi"},
                            "status": "SUCCEEDED",
                            "oa": 0.9521,
                            "aa": 0.9478,
                            "kappa": 0.9412,
                        }
                    ],
                    "model_versions": [
                        {
                            "id": 1,
                            "model_name": "SpectralSpatialTransformer",
                            "version_no": "v1.0.0",
                            "status": "VERIFIED",
                        }
                    ],
                    "inference_tasks": [
                        {
                            "id": 1,
                            "project_id": 1,
                            "dataset_id": 1,
                            "model_version_id": 1,
                            "task_name": "scene_a_classification",
                            "status": "SUCCEEDED",
                            "progress": 100.0,
                        }
                    ],
                }
            )

    def _read(self) -> dict[str, Any]:
        return json.loads(self.file_path.read_text(encoding="utf-8"))

    def _write(self, content: dict[str, Any]) -> None:
        self.file_path.write_text(
            json.dumps(content, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    def list(self, key: str) -> list[dict[str, Any]]:
        return self._read().get(key, [])

    def get(self, key: str, item_id: int) -> dict[str, Any] | None:
        for item in self.list(key):
            if item["id"] == item_id:
                return item
        return None

    def create(self, key: str, payload: dict[str, Any]) -> dict[str, Any]:
        db = self._read()
        items = db.get(key, [])
        next_id = max([item["id"] for item in items], default=0) + 1
        entity = {"id": next_id, **payload}
        items.append(entity)
        db[key] = items
        self._write(db)
        return entity


store = JsonStore(settings.data_file)
