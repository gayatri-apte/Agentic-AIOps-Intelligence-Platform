from fastapi import APIRouter, Depends, HTTPException, Query, Path
from sqlalchemy.orm import Session
from typing import List
from app.schemas.metric_schema import MetricResponse

from app.services.metric_service import MetricService

from app.database.db import get_db
# from app.database.crud import (
#     get_latest_metric,
#     get_recent_metrics,
#     get_metric_by_id,
#     get_metric_history,
#     get_servers,
# )

router = APIRouter()

@router.get(
    "/test-db",
    tags=["System"],
    summary="check the database connectivity",
    description="Tests whether PostgreSQL connection is working"
    )
def test_database(db: Session = Depends(get_db)):

    return {
        "message": "Database Connected Successfully"
    }
@router.get(
    "/metrics/test",
    response_model=List[MetricResponse],
    )
def get_metrics_test(db: Session = Depends(get_db)):

    metrics = MetricService.history(db=db, limit=5, offset=0)

    return metrics

#API 1 - Latest Metric
@router.get(
    "/metrics/latest",
    response_model=MetricResponse,
    tags=["Telemetry"],
    summary="Get latest telemetry",
    description="Returns the newest telemetry  collected from Redfish.",
    responses={
        404:{
            "description":"No telemetry found"
        }
    }
)
def latest_metric(
    db: Session = Depends(get_db)
):

    metric = MetricService.latest(db)

    if metric is None:
        raise HTTPException(
            status_code=404,
            detail="No metrics found"
        )

    return metric

#API 2 - Metric History
@router.get(
    "/metrics/history",
    response_model=List[MetricResponse],
    tags=["Metrics"],
    summary="Get historical telemetry",
    description="""
    Returns historical telemetry
    stored in PostgreSQL.
    """,
    responses={
        200:{
            "description":"Telemetry "
        }
    }
)
def metric_history(
    limit:int = Query(
        default=100,
        ge=1,
        le=1000,
        description="Maximum number of records"
    ),
    offset: int = Query(
        default=0,
        ge=0,
        description="Starting record offset"
    ),
    db: Session = Depends(get_db)
):

    return MetricService.history(
        db=db,
        limit=limit,
        offset=offset
    )

#API 3 - history filter
@router.get(
    "/metrics/filter",
    response_model=List[MetricResponse],
    tags=["Metrics"],
    summary="Filter telemetry records",
    description="""
    Filter telemetry records
    using multiple parameters.

    Supports sorting and pagination.
    """

)
def filter_metric_history(

    server_name: str | None =Query(
        default=None,
        description="Filter by server name"
    ),

    health: str | None = Query(
        default=None,
        description="Server Health"
    ),

    power_state: str | None = Query(
        default=None,
        description="Current power state"
    ),

    min_cpu_temp: float | None = Query(
        default=None,
        description="Minimum CPU temperature"
    ),

    max_cpu_temp: float | None = Query(
        default=None,
        description="Maximum CPU temperature"
    ),

    sort_by: str = Query(
        default="timestamp",
        description="column to sort by"
    ),

    order: str = Query(
        default="desc",
        pattern="^(asc|desc)$",
        description="Sort Order"
    ),

    limit: int = Query(
        default=100,
        ge=1,
        le=1000,
        description="maximum records returned"
    ),

    offset: int = Query(default=0, ge=0, description="Pagination offset"),

    db: Session = Depends(get_db)

):

    return MetricService.filter(

        db=db,

        server_name=server_name,

        health=health,

        power_state=power_state,

        min_cpu_temp=min_cpu_temp,

        max_cpu_temp=max_cpu_temp,

        sort_by=sort_by,

        order=order,

        limit=limit,

        offset=offset

    )

#API 4 - Metric by ID
@router.get(
    "/metrics/{metric_id}",
    response_model=MetricResponse,
    tags=["Metrics"],
    summary="Get metric by ID",
    description="Returns one telemetry record."
)
def metric_by_id(
    metric_id: int = Path(
        ...,
        gt=0,
        title="Metric ID",
        description="Metric ID"
    ),
    db: Session = Depends(get_db)
):

    metric = MetricService.metric(
        db=db,
        metric_id=metric_id
    )

    return metric

#API 5 - Servers
@router.get(
    "/servers",
    tags=["Servers"],
    summary="List monitored servers",
    description="Returns all unique servers stored in the database."

    )
def servers(
    db: Session = Depends(get_db)
):

    return MetricService.servers(db)
