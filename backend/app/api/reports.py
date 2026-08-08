from fastapi import (
    APIRouter,
    Depends,
    Query,
)
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.report_schema import (
    TelemetryReportResponse,
)
from app.services.report_service import (
    ReportService,
)


router = APIRouter(
    prefix="/reports",
    tags=["Reports"],
)


@router.get(
    "/summary",
    response_model=TelemetryReportResponse,
    summary="Generate telemetry summary",
)
def report_summary(
    hours: int = Query(
        default=24,
        ge=1,
        le=720,
        description=(
            "Number of previous hours "
            "included in the report"
        ),
    ),
    db: Session = Depends(get_db),
):
    return ReportService.generate_summary(
        db,
        hours=hours,
    )