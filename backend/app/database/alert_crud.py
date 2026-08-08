from datetime import datetime

from sqlalchemy.orm import Session

from app.database.models import Alert


def create_alert(
    db: Session,
    *,
    metric_id: int | None,
    server_name: str,
    alert_type: str,
    severity: str,
    title: str,
    message: str,
) -> Alert:
    alert = Alert(
        metric_id=metric_id,
        server_name=server_name,
        alert_type=alert_type,
        severity=severity,
        title=title,
        message=message,
    )

    db.add(alert)
    db.commit()
    db.refresh(alert)

    return alert


def get_alert_by_id(
    db: Session,
    alert_id: int,
) -> Alert | None:
    return (
        db.query(Alert)
        .filter(Alert.id == alert_id)
        .first()
    )


def get_alerts(
    db: Session,
    *,
    limit: int = 100,
    offset: int = 0,
    severity: str | None = None,
    acknowledged: bool | None = None,
    resolved: bool | None = None,
) -> list[Alert]:
    query = db.query(Alert)

    if severity:
        query = query.filter(
            Alert.severity == severity
        )

    if acknowledged is not None:
        query = query.filter(
            Alert.acknowledged == acknowledged
        )

    if resolved is not None:
        query = query.filter(
            Alert.resolved == resolved
        )

    return (
        query
        .order_by(Alert.timestamp.desc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def get_active_alerts(
    db: Session,
    *,
    limit: int = 100,
) -> list[Alert]:
    return (
        db.query(Alert)
        .filter(Alert.resolved.is_(False))
        .order_by(Alert.timestamp.desc())
        .limit(limit)
        .all()
    )


def get_active_alert_by_type(
    db: Session,
    *,
    server_name: str,
    alert_type: str,
) -> Alert | None:
    return (
        db.query(Alert)
        .filter(
            Alert.server_name == server_name,
            Alert.alert_type == alert_type,
            Alert.resolved.is_(False),
        )
        .first()
    )


def acknowledge_alert(
    db: Session,
    alert: Alert,
) -> Alert:
    if not alert.acknowledged:
        alert.acknowledged = True
        alert.acknowledged_at = datetime.utcnow()

        db.commit()
        db.refresh(alert)

    return alert


def resolve_alert(
    db: Session,
    alert: Alert,
) -> Alert:
    if not alert.resolved:
        alert.resolved = True
        alert.resolved_at = datetime.utcnow()

        db.commit()
        db.refresh(alert)

    return alert


def resolve_active_alert_by_type(
    db: Session,
    *,
    server_name: str,
    alert_type: str,
) -> Alert | None:
    alert = get_active_alert_by_type(
        db,
        server_name=server_name,
        alert_type=alert_type,
    )

    if alert is None:
        return None

    return resolve_alert(db, alert)