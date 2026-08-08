import pandas as pd

from sqlalchemy.orm import Session

from app.database.models import ServerMetric


FEATURE_COLUMNS = [
    "cpu1_temp_c",
    "intake_temp_c",
    "fan1_rpm",
    "fan2_rpm",
    "power_consumed_watts",
    "average_power_watts",
]


class AnomalyDataService:

    @staticmethod
    def get_recent_metrics(
        db: Session,
        limit: int = 200,
    ):
        return (
            db.query(ServerMetric)
            .order_by(
                ServerMetric.timestamp.desc()
            )
            .limit(limit)
            .all()
        )

    @staticmethod
    def metrics_to_dataframe(
        metrics,
    ) -> pd.DataFrame:

        rows = []

        for metric in metrics:
            rows.append({
                "id": metric.id,
                "timestamp": metric.timestamp,
                "server_name":
                    metric.server_name,

                "cpu1_temp_c":
                    metric.cpu1_temp_c,

                "intake_temp_c":
                    metric.intake_temp_c,

                "fan1_rpm":
                    metric.fan1_rpm,

                "fan2_rpm":
                    metric.fan2_rpm,

                "power_consumed_watts":
                    metric.power_consumed_watts,

                "average_power_watts":
                    metric.average_power_watts,
            })

        dataframe = pd.DataFrame(rows)

        if dataframe.empty:
            return dataframe

        for column in FEATURE_COLUMNS:
            dataframe[column] = (
                pd.to_numeric(
                    dataframe[column],
                    errors="coerce",
                )
            )

        dataframe = dataframe.dropna(
            subset=FEATURE_COLUMNS
        )

        dataframe = dataframe.sort_values(
            "timestamp"
        )

        return dataframe

    @staticmethod
    def get_training_dataframe(
        db: Session,
        limit: int = 200,
    ) -> pd.DataFrame:

        metrics = (
            AnomalyDataService
            .get_recent_metrics(
                db,
                limit=limit,
            )
        )

        return (
            AnomalyDataService
            .metrics_to_dataframe(metrics)
        )