from pydantic import BaseModel, Field


class SampleSetCreate(BaseModel):
    project_id: int = 1
    dataset_id: int
    schema_name: str
    sample_set_name: str
    train_per_class: int = Field(default=20, ge=1)
    val_per_class: int = Field(default=5, ge=0)
    sample_count: int = Field(default=0, ge=0)


class SampleSetItem(SampleSetCreate):
    id: int
    version_no: str
    status: str
