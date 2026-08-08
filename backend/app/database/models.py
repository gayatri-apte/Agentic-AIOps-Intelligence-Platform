from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import Boolean
from sqlalchemy import Text
from sqlalchemy import ForeignKey

from datetime import datetime

from app.database.db import Base


class ServerMetric(Base):

    __tablename__ = "server_metrics"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    server_name = Column(String)

    manufacturer = Column(String)

    model = Column(String)

    power_state = Column(String)

    health = Column(String)

    cpu_count = Column(Integer)

    logical_processors = Column(Integer)

    memory_gb = Column(Float)

    cpu1_temp_c = Column(Float)

    intake_temp_c = Column(Float)

    fan1_rpm = Column(Float)

    fan2_rpm = Column(Float)

    power_consumed_watts = Column(Float)

    power_allocated_watts = Column(Float)

    average_power_watts = Column(Float)

    max_power_watts = Column(Float)

    min_power_watts = Column(Float)

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    metric_id = Column(
        Integer,
        ForeignKey("server_metrics.id"),
        nullable=True,
        index=True,
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
        index=True,
    )

    server_name = Column(
        String(255),
        nullable=False,
        index=True,
    )

    alert_type = Column(
        String(100),
        nullable=False,
        index=True,
    )

    severity = Column(
        String(50),
        nullable=False,
        index=True,
    )

    title = Column(
        String(255),
        nullable=False,
    )

    message = Column(
        Text,
        nullable=False,
    )

    acknowledged = Column(
        Boolean,
        default=False,
        nullable=False,
    )

    acknowledged_at = Column(
        DateTime,
        nullable=True,
    )

    resolved = Column(
        Boolean,
        default=False,
        nullable=False,
        index=True,
    )

    resolved_at = Column(
        DateTime,
        nullable=True,
    )


class Anomaly(Base):

    __tablename__ = "anomalies"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    metric_id = Column(
        Integer,
        ForeignKey("server_metrics.id"),
        nullable=False,
        index=True,
    )

    timestamp = Column(
        DateTime,
        nullable=False,
        index=True,
    )

    server_name = Column(
        String(255),
        nullable=False,
        index=True,
    )

    anomaly_score = Column(
        Float,
        nullable=False,
    )

    statistical_score = Column(
        Float,
        nullable=True,
    )

    isolation_forest_score = Column(
        Float,
        nullable=True,
    )

    detection_method = Column(
        String(100),
        nullable=False,
    )

    reason = Column(
        Text,
        nullable=False,
    )

    resolved = Column(
        Boolean,
        default=False,
        nullable=False,
        index=True,
    )

    resolved_at = Column(
        DateTime,
        nullable=True,
    )


class AIInsight(Base):

    __tablename__ = "ai_insights"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    metric_id = Column(
        Integer,
        ForeignKey("server_metrics.id"),
        nullable=False,
        index=True,
    )

    anomaly_id = Column(
        Integer,
        ForeignKey("anomalies.id"),
        nullable=True,
        index=True,
    )

    timestamp = Column(
        DateTime,
        nullable=False,
        index=True,
    )

    server_name = Column(
        String(255),
        nullable=False,
        index=True,
    )

    insight_type = Column(
        String(100),
        nullable=False,
        index=True,
    )

    severity = Column(
        String(50),
        nullable=False,
    )

    confidence = Column(
        Float,
        nullable=False,
    )

    title = Column(
        String(255),
        nullable=False,
    )

    summary = Column(
        Text,
        nullable=False,
    )

    evidence = Column(
        Text,
        nullable=False,
    )

    recommendation = Column(
        Text,
        nullable=False,
    )

    resolved = Column(
        Boolean,
        default=False,
        nullable=False,
        index=True,
    )

    resolved_at = Column(
        DateTime,
        nullable=True,
    )