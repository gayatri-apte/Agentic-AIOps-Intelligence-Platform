from typing import List

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Path,
    Query,
)
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.alert_schema import (
    AlertActionResponse,
    AlertResponse,
)
from app.services.alert_service import (
    AlertNotFoundException,
    AlertService,
)


router = APIRouter(
    prefix="/alerts",
    tags=["Alerts"],
)


@router.get(
    "",
    response_model=List[AlertResponse],
    summary="Get alert history",
)
def list_alerts(
    limit: int = Query(
        default=100,
        ge=1,
        le=1000,
    ),
    offset: int = Query(
        default=0,
        ge=0,
    ),
    severity: str | None = Query(
        default=None,
        pattern="^(warning|critical)$",
    ),
    acknowledged: bool | None = None,
    resolved: bool | None = None,
    db: Session = Depends(get_db),
):
    return AlertService.list_alerts(
        db,
        limit=limit,
        offset=offset,
        severity=severity,
        acknowledged=acknowledged,
        resolved=resolved,
    )


@router.get(
    "/active",
    response_model=List[AlertResponse],
    summary="Get active alerts",
)
def active_alerts(
    limit: int = Query(
        default=100,
        ge=1,
        le=1000,
    ),
    db: Session = Depends(get_db),
):
    return AlertService.active_alerts(
        db,
        limit=limit,
    )


@router.patch(
    "/{alert_id}/acknowledge",
    response_model=AlertActionResponse,
    summary="Acknowledge an alert",
)
def acknowledge(
    alert_id: int = Path(
        ...,
        gt=0,
    ),
    db: Session = Depends(get_db),
):
    try:
        alert = AlertService.acknowledge(
            db,
            alert_id,
        )

    except AlertNotFoundException:
        raise HTTPException(
            status_code=404,
            detail="Alert not found",
        )

    return {
        "success": True,
        "message": "Alert acknowledged",
        "alert": alert,
    }


@router.patch(
    "/{alert_id}/resolve",
    response_model=AlertActionResponse,
    summary="Resolve an alert",
)
def resolve(
    alert_id: int = Path(
        ...,
        gt=0,
    ),
    db: Session = Depends(get_db),
):
    try:
        alert = AlertService.resolve(
            db,
            alert_id,
        )

    except AlertNotFoundException:
        raise HTTPException(
            status_code=404,
            detail="Alert not found",
        )

    return {
        "success": True,
        "message": "Alert resolved",
        "alert": alert,
    }