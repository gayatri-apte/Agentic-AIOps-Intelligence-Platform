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

from app.schemas.insight_schema import (
    InsightActionResponse,
    InsightResponse,
)

from app.services.insight_service import (
    InsightNotFoundException,
    InsightService,
)


router = APIRouter(
    prefix="/insights",
    tags=["AI Insights"],
)


@router.get(
    "",
    response_model=
        List[InsightResponse],
    summary="Get insight history",
)
def insight_history(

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
        InsightService
        .list_insights(
            db,
            limit=limit,
            offset=offset,
            resolved=resolved,
        )
    )


@router.get(
    "/active",
    response_model=
        List[InsightResponse],
    summary="Get active insights",
)
def active_insights(

    limit: int = Query(
        default=100,
        ge=1,
        le=1000,
    ),

    db: Session =
        Depends(get_db),
):

    return (
        InsightService
        .active_insights(
            db,
            limit=limit,
        )
    )


@router.get(
    "/latest",
    response_model=
        InsightResponse,
    summary="Get latest insight",
)
def latest_insight(

    db: Session =
        Depends(get_db),

):

    insight = (
        InsightService.latest(
            db
        )
    )

    if insight is None:

        raise HTTPException(
            status_code=404,
            detail=(
                "No AI insights found"
            ),
        )

    return insight


@router.patch(
    "/{insight_id}/resolve",
    response_model=
        InsightActionResponse,
)
def resolve(

    insight_id: int = Path(
        ...,
        gt=0,
    ),

    db: Session =
        Depends(get_db),
):

    try:

        insight = (
            InsightService.resolve(
                db,
                insight_id,
            )
        )

    except (
        InsightNotFoundException
    ):

        raise HTTPException(
            status_code=404,
            detail=(
                "Insight not found"
            ),
        )

    return {
        "success": True,

        "message":
            "Insight resolved",

        "insight":
            insight,
    }