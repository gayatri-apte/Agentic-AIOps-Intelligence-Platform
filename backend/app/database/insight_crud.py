from datetime import datetime

from sqlalchemy.orm import Session

from app.database.models import (
    AIInsight,
)


def create_insight(
    db: Session,
    *,
    metric_id: int,
    anomaly_id: int | None,
    timestamp,
    server_name: str,
    insight_type: str,
    severity: str,
    confidence: float,
    title: str,
    summary: str,
    evidence: str,
    recommendation: str,
):

    insight = AIInsight(
        metric_id=metric_id,
        anomaly_id=anomaly_id,
        timestamp=timestamp,
        server_name=server_name,
        insight_type=insight_type,
        severity=severity,
        confidence=confidence,
        title=title,
        summary=summary,
        evidence=evidence,
        recommendation=recommendation,
    )

    db.add(insight)
    db.commit()
    db.refresh(insight)

    return insight


def get_insight_by_id(
    db: Session,
    insight_id: int,
):

    return (
        db.query(AIInsight)
        .filter(
            AIInsight.id == insight_id
        )
        .first()
    )


def get_active_insight_by_type(
    db: Session,
    *,
    server_name: str,
    insight_type: str,
):

    return (
        db.query(AIInsight)
        .filter(
            AIInsight.server_name
            == server_name,

            AIInsight.insight_type
            == insight_type,

            AIInsight.resolved
            .is_(False),
        )
        .first()
    )


def get_insights(
    db: Session,
    *,
    limit: int = 100,
    offset: int = 0,
    resolved: bool | None = None,
):

    query = db.query(
        AIInsight
    )

    if resolved is not None:
        query = query.filter(
            AIInsight.resolved
            == resolved
        )

    return (
        query
        .order_by(
            AIInsight.timestamp.desc()
        )
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_active_insights(
    db: Session,
    *,
    limit: int = 100,
):

    return (
        db.query(AIInsight)
        .filter(
            AIInsight.resolved
            .is_(False)
        )
        .order_by(
            AIInsight.timestamp.desc()
        )
        .limit(limit)
        .all()
    )


def get_latest_insight(
    db: Session,
):

    return (
        db.query(AIInsight)
        .order_by(
            AIInsight.timestamp.desc()
        )
        .first()
    )


def update_insight(
    db: Session,
    insight,
    *,
    metric_id: int,
    anomaly_id: int | None,
    timestamp,
    severity: str,
    confidence: float,
    title: str,
    summary: str,
    evidence: str,
    recommendation: str,
):

    insight.metric_id = metric_id
    insight.anomaly_id = anomaly_id
    insight.timestamp = timestamp
    insight.severity = severity
    insight.confidence = confidence
    insight.title = title
    insight.summary = summary
    insight.evidence = evidence
    insight.recommendation = (
        recommendation
    )

    db.commit()
    db.refresh(insight)

    return insight


def resolve_insight(
    db: Session,
    insight,
):

    if not insight.resolved:

        insight.resolved = True
        insight.resolved_at = (
            datetime.utcnow()
        )

        db.commit()
        db.refresh(insight)

    return insight


def resolve_other_active_insights(
    db: Session,
    *,
    server_name: str,
    keep_type: str | None = None,
):

    query = (
        db.query(AIInsight)
        .filter(
            AIInsight.server_name
            == server_name,

            AIInsight.resolved
            .is_(False),
        )
    )

    if keep_type is not None:
        query = query.filter(
            AIInsight.insight_type
            != keep_type
        )

    insights = query.all()

    for insight in insights:
        insight.resolved = True
        insight.resolved_at = (
            datetime.utcnow()
        )

    if insights:
        db.commit()

    return insights