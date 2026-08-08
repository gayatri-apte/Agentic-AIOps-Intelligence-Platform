from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AnomalyResponse(BaseModel):

    id: int
    metric_id: int

    timestamp: datetime
    server_name: str

    anomaly_score: float

    statistical_score: float | None
    isolation_forest_score: float | None

    detection_method: str
    reason: str

    resolved: bool
    resolved_at: datetime | None

    model_config = ConfigDict(
        from_attributes=True
    )


class AnomalyActionResponse(BaseModel):

    success: bool
    message: str
    anomaly: AnomalyResponse