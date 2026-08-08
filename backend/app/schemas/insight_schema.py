from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
)


class InsightResponse(BaseModel):

    id: int

    metric_id: int
    anomaly_id: int | None

    timestamp: datetime

    server_name: str

    insight_type: str

    severity: str

    confidence: float

    title: str

    summary: str

    evidence: str

    recommendation: str

    resolved: bool

    resolved_at: datetime | None

    model_config = ConfigDict(
        from_attributes=True
    )


class InsightActionResponse(
    BaseModel
):

    success: bool

    message: str

    insight: InsightResponse