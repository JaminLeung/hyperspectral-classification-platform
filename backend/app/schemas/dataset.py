from pydantic import BaseModel, Field


class DatasetCreate(BaseModel):
    project_id: int = 1
    dataset_name: str
    scene_name: str
    sensor_type: str
    acquisition_date: str | None = None
    band_count: int = Field(default=0, ge=0)
    width: int = Field(default=0, ge=0)
    height: int = Field(default=0, ge=0)
    spatial_resolution: float | None = None
    storage_path: str | None = None


class DatasetItem(DatasetCreate):
    id: int
    status: str
