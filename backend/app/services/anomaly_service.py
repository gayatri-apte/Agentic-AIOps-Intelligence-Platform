from sqlalchemy.orm import Session

from app.database.anomaly_crud import (
    create_anomaly,
    get_active_anomalies,
    get_anomalies,
    get_anomaly_by_id,
    get_anomaly_by_metric_id,
    resolve_anomaly,
)

from app.ml.anomaly_detector import (
    IsolationForestDetector,
)

from app.services.anomaly_data_service import (
    AnomalyDataService,
)

from app.services.root_cause_service import (
    RootCauseService,
)

from app.services.statistical_anomaly_service import (
    StatisticalAnomalyService,
)


class AnomalyNotFoundException(
    Exception
):
    pass


class AnomalyService:

    MIN_TRAINING_RECORDS = 20

    @staticmethod
    def evaluate_metric(
        db: Session,
        metric,
    ):

        dataframe = (
            AnomalyDataService
            .get_training_dataframe(
                db,
                limit=200,
            )
        )

        if (
            dataframe is None
            or len(dataframe)
            <
            AnomalyService
            .MIN_TRAINING_RECORDS
        ):
            return None

        statistical_result = (
            StatisticalAnomalyService
            .analyze(dataframe)
        )

        detector = (
            IsolationForestDetector(
                contamination=0.05
            )
        )

        ml_result = (
            detector.detect(
                dataframe
            )
        )

        statistical_anomaly = (
            statistical_result[
                "is_anomaly"
            ]
        )

        ml_anomaly = (
            ml_result[
                "is_anomaly"
            ]
        )

        is_anomaly = (
            statistical_anomaly
            or ml_anomaly
        )

        if not is_anomaly:
            return None

        existing = (
            get_anomaly_by_metric_id(
                db,
                metric.id,
            )
        )

        if existing:
            return existing

        statistical_score = (
            statistical_result[
                "score"
            ]
        )

        isolation_score = (
            ml_result[
                "anomaly_score"
            ]
        )

        combined_score = max(
            statistical_score,
            isolation_score,
        )

        reasons = []

        reasons.extend(
            statistical_result[
                "reasons"
            ]
        )

        reasons.extend(
            RootCauseService
            .analyze(metric)
        )

        if ml_anomaly:
            reasons.append(
                ml_result["message"]
            )

        unique_reasons = list(
            dict.fromkeys(reasons)
        )

        detection_methods = []

        if statistical_anomaly:
            detection_methods.append(
                "statistical"
            )

        if ml_anomaly:
            detection_methods.append(
                "isolation_forest"
            )

        return create_anomaly(
            db,

            metric_id=metric.id,

            timestamp=
                metric.timestamp,

            server_name=
                metric.server_name,

            anomaly_score=
                combined_score,

            statistical_score=
                statistical_score,

            isolation_forest_score=
                isolation_score,

            detection_method=
                "+".join(
                    detection_methods
                ),

            reason=
                " ".join(
                    unique_reasons
                ),
        )

    @staticmethod
    def list_anomalies(
        db: Session,
        limit: int = 100,
        offset: int = 0,
        resolved: bool | None = None,
    ):

        return get_anomalies(
            db,
            limit=limit,
            offset=offset,
            resolved=resolved,
        )

    @staticmethod
    def active_anomalies(
        db: Session,
        limit: int = 100,
    ):

        return get_active_anomalies(
            db,
            limit=limit,
        )

    @staticmethod
    def resolve(
        db: Session,
        anomaly_id: int,
    ):

        anomaly = (
            get_anomaly_by_id(
                db,
                anomaly_id,
            )
        )

        if anomaly is None:
            raise (
                AnomalyNotFoundException()
            )

        return resolve_anomaly(
            db,
            anomaly,
        )