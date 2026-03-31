from typing import Any

from pydantic import BaseModel, Field


class TrainTaskCreate(BaseModel):
    project_id: int = 1
    dataset_id: int
    sample_set_id: int
    task_name: str
    model_family: str
    model_name: str
    train_mode: str
    params: dict[str, Any] = Field(default_factory=dict)
    resource_spec: dict[str, Any] = Field(default_factory=dict)


class TrainTaskItem(TrainTaskCreate):
    id: int
    status: str
    oa: float | None = None
    aa: float | None = None
    kappa: float | None = None
