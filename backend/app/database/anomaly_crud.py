from datetime import datetime

from sqlalchemy.orm import Session

from app.database.models import (
    Anomaly,
)


def create_anomaly(
    db: Session,
    *,
    metric_id: int,
    timestamp,
    server_name: str,
    anomaly_score: float,
    statistical_score: float | None,
    isolation_forest_score: float | None,
    detection_method: str,
    reason: str,
):

    anomaly = Anomaly(
        metric_id=metric_id,
        timestamp=timestamp,
        server_name=server_name,
        anomaly_score=anomaly_score,
        statistical_score=statistical_score,
        isolation_forest_score=
            isolation_forest_score,
        detection_method=
            detection_method,
        reason=reason,
    )

    db.add(anomaly)
    db.commit()
    db.refresh(anomaly)

    return anomaly


def get_anomaly_by_id(
    db: Session,
    anomaly_id: int,
):

    return (
        db.query(Anomaly)
        .filter(
            Anomaly.id
            == anomaly_id
        )
        .first()
    )


def get_anomaly_by_metric_id(
    db: Session,
    metric_id: int,
):

    return (
        db.query(Anomaly)
        .filter(
            Anomaly.metric_id
            == metric_id
        )
        .first()
    )


def get_anomalies(
    db: Session,
    *,
    limit: int = 100,
    offset: int = 0,
    resolved: bool | None = None,
):

    query = db.query(
        Anomaly
    )

    if resolved is not None:
        query = query.filter(
            Anomaly.resolved
            == resolved
        )

    return (
        query
        .order_by(
            Anomaly.timestamp.desc()
        )
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_active_anomalies(
    db: Session,
    limit: int = 100,
):

    return (
        db.query(Anomaly)
        .filter(
            Anomaly.resolved
            .is_(False)
        )
        .order_by(
            Anomaly.timestamp.desc()
        )
        .limit(limit)
        .all()
    )


def resolve_anomaly(
    db: Session,
    anomaly,
):

    anomaly.resolved = True

    anomaly.resolved_at = (
        datetime.utcnow()
    )

    db.commit()
    db.refresh(anomaly)

    return anomaly