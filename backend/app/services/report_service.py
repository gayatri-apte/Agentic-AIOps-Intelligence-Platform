from datetime import (
    datetime,
    timedelta,
)

from sqlalchemy import (
    case,
    distinct,
    func,
)
from sqlalchemy.orm import Session

from app.database.models import (
    Alert,
    ServerMetric,
)


class ReportService:

    @staticmethod
    def generate_summary(
        db: Session,
        *,
        hours: int = 24,
    ) -> dict:
        start_time = (
            datetime.utcnow()
            - timedelta(hours=hours)
        )

        metric_summary = (
            db.query(
                func.count(
                    ServerMetric.id
                ).label("total_records"),

                func.count(
                    distinct(
                        ServerMetric.server_name
                    )
                ).label("server_count"),

                func.avg(
                    ServerMetric.cpu1_temp_c
                ).label("average_cpu"),

                func.max(
                    ServerMetric.cpu1_temp_c
                ).label("maximum_cpu"),

                func.min(
                    ServerMetric.cpu1_temp_c
                ).label("minimum_cpu"),

                func.avg(
                    ServerMetric.power_consumed_watts
                ).label("average_power"),

                func.max(
                    ServerMetric.power_consumed_watts
                ).label("maximum_power"),

                func.min(
                    ServerMetric.power_consumed_watts
                ).label("minimum_power"),

                func.avg(
                    ServerMetric.fan1_rpm
                ).label("average_fan"),

                func.max(
                    ServerMetric.fan1_rpm
                ).label("maximum_fan"),

                func.min(
                    ServerMetric.fan1_rpm
                ).label("minimum_fan"),

                func.sum(
                    case(
                        (
                            func.lower(
                                ServerMetric.health
                            ) == "ok",
                            1,
                        ),
                        else_=0,
                    )
                ).label("healthy_records"),

                func.sum(
                    case(
                        (
                            func.lower(
                                ServerMetric.health
                            ) == "warning",
                            1,
                        ),
                        else_=0,
                    )
                ).label("warning_records"),

                func.sum(
                    case(
                        (
                            func.lower(
                                ServerMetric.health
                            ) == "critical",
                            1,
                        ),
                        else_=0,
                    )
                ).label("critical_records"),
            )
            .filter(
                ServerMetric.timestamp
                >= start_time
            )
            .one()
        )

        active_alerts = (
            db.query(func.count(Alert.id))
            .filter(
                Alert.resolved.is_(False)
            )
            .scalar()
        )

        critical_alerts = (
            db.query(func.count(Alert.id))
            .filter(
                Alert.resolved.is_(False),
                Alert.severity == "critical",
            )
            .scalar()
        )

        def rounded(value):
            if value is None:
                return None

            return round(float(value), 2)

        return {
            "generated_at": datetime.utcnow(),
            "hours": hours,

            "total_records":
                metric_summary.total_records or 0,

            "server_count":
                metric_summary.server_count or 0,

            "average_cpu_temp_c":
                rounded(
                    metric_summary.average_cpu
                ),

            "maximum_cpu_temp_c":
                rounded(
                    metric_summary.maximum_cpu
                ),

            "minimum_cpu_temp_c":
                rounded(
                    metric_summary.minimum_cpu
                ),

            "average_power_watts":
                rounded(
                    metric_summary.average_power
                ),

            "maximum_power_watts":
                rounded(
                    metric_summary.maximum_power
                ),

            "minimum_power_watts":
                rounded(
                    metric_summary.minimum_power
                ),

            "average_fan_rpm":
                rounded(
                    metric_summary.average_fan
                ),

            "maximum_fan_rpm":
                rounded(
                    metric_summary.maximum_fan
                ),

            "minimum_fan_rpm":
                rounded(
                    metric_summary.minimum_fan
                ),

            "healthy_records":
                metric_summary.healthy_records or 0,

            "warning_records":
                metric_summary.warning_records or 0,

            "critical_records":
                metric_summary.critical_records or 0,

            "active_alerts":
                active_alerts or 0,

            "critical_alerts":
                critical_alerts or 0,
        }