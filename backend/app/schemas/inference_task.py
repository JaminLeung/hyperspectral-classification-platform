from pydantic import BaseModel


class InferenceTaskCreate(BaseModel):
    project_id: int = 1
    dataset_id: int
    model_version_id: int
    task_name: str


class InferenceTaskItem(InferenceTaskCreate):
    id: int
    status: str
    progress: float


class InferenceResult(BaseModel):
    inference_task_id: int
    result_name: str
    preview_png_path: str
    raster_path: str
    legend: list[dict[str, str]]
