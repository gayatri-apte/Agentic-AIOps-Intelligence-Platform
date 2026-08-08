from operator import and_
from app.database.models import ServerMetric
from sqlalchemy import and_
from sqlalchemy.orm import Session


def save_metric(
    db,
    metric_data
):

    metric = ServerMetric(
        **metric_data
    )

    db.add(metric)

    db.commit()

    db.refresh(metric)

    return metric


def get_recent_metrics(
    db,
    limit=100
):

    return db.query(
        ServerMetric
    ).order_by(
        ServerMetric.timestamp.desc()
    ).limit(
        limit
    ).all()

def get_latest_metric(db):
    return (
        db.query(ServerMetric)
        .order_by(ServerMetric.timestamp.desc())
        .first()
    )

def get_metric_by_id(db, metric_id):
    return (
        db.query(ServerMetric)
        .filter(ServerMetric.id == metric_id)
        .first()
    )

def get_metric_history(db, limit=100, offset=0):
    return (
        db.query(ServerMetric)
        .order_by(ServerMetric.timestamp.desc())
        .limit(limit)
        .offset(offset)
        .all()
    )

def get_servers(db):
    servers = (
        db.query(ServerMetric.server_name)
        .distinct()
        .all()
    )
    return [server[0] for server in servers]

def filter_metrics(
    db: Session,
    server_name=None,
    health=None,
    power_state=None,
    min_cpu_temp=None,
    max_cpu_temp=None,
    sort_by="timestamp",
    order="desc",
    limit=100,
    offset=0,
):
    query = db.query(ServerMetric)    #dynamic query construction is used here and combine multiple filters in single endpoint

    if server_name:
        query = query.filter(
            ServerMetric.server_name == server_name
        )

    if health:
        query = query.filter(
            ServerMetric.health == health
        )

    if power_state:
        query = query.filter(
            ServerMetric.power_state == power_state
        )

    if min_cpu_temp is not None:
        query = query.filter(
            ServerMetric.cpu1_temp_c >= min_cpu_temp
        )

    if max_cpu_temp is not None:
        query = query.filter(
            ServerMetric.cpu1_temp_c <= max_cpu_temp
        )
    column = getattr(
        ServerMetric,
        sort_by,
        ServerMetric.timestamp
    )
    if order.lower() == "asc":
        query = query.order_by(
            column.asc()
        )
    else:
        query = query.order_by(
            column.desc()
        )

    return (
        query
        .offset(offset)
        .limit(limit)
        .all()
    )

