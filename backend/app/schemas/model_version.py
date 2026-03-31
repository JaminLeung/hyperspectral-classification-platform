from pydantic import BaseModel


class ModelPublishResponse(BaseModel):
    model_version_id: int
    service_name: str
    endpoint_url: str
    status: str
