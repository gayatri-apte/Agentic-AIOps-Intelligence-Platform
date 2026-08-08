from datetime import datetime

from pydantic import BaseModel, ConfigDict


class AlertResponse(BaseModel):
    id: int
    metric_id: int | None

    timestamp: datetime
    server_name: str

    alert_type: str
    severity: str

    title: str
    message: str

    acknowledged: bool
    acknowledged_at: datetime | None

    resolved: bool
    resolved_at: datetime | None

    model_config = ConfigDict(
        from_attributes=True
    )


class AlertActionResponse(BaseModel):
    success: bool
    message: str
    alert: AlertResponse