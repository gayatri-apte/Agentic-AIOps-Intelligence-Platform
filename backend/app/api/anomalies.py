from typing import List

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Path,
    Query,
)

from sqlalchemy.orm import Session

from app.database.db import (
    get_db,
)

from app.schemas.anomaly_schema import (
    AnomalyActionResponse,
    AnomalyResponse,
)

from app.services.anomaly_service import (
    AnomalyNotFoundException,
    AnomalyService,
)


router = APIRouter(
    prefix="/anomalies",
    tags=["Anomalies"],
)


@router.get(
    "",
    response_model=
        List[AnomalyResponse],
    summary="Get anomaly history",
)
def anomaly_history(

    limit: int = Query(
        default=100,
        ge=1,
        le=1000,
    ),

    offset: int = Query(
        default=0,
        ge=0,
    ),

    resolved:
        bool | None = None,

    db: Session =
        Depends(get_db),
):

    return (
        AnomalyService
        .list_anomalies(
            db,
            limit=limit,
            offset=offset,
            resolved=resolved,
        )
    )


@router.get(
    "/active",
    response_model=
        List[AnomalyResponse],
    summary="Get active anomalies",
)
def active_anomalies(

    limit: int = Query(
        default=100,
        ge=1,
        le=1000,
    ),

    db: Session =
        Depends(get_db),
):

    return (
        AnomalyService
        .active_anomalies(
            db,
            limit=limit,
        )
    )


@router.patch(
    "/{anomaly_id}/resolve",
    response_model=
        AnomalyActionResponse,
)
def resolve(

    anomaly_id: int = Path(
        ...,
        gt=0,
    ),

    db: Session =
        Depends(get_db),
):

    try:

        anomaly = (
            AnomalyService
            .resolve(
                db,
                anomaly_id,
            )
        )

    except (
        AnomalyNotFoundException
    ):

        raise HTTPException(
            status_code=404,
            detail=(
                "Anomaly not found"
            ),
        )

    return {
        "success": True,
        "message":
            "Anomaly resolved",
        "anomaly":
            anomaly,
    }