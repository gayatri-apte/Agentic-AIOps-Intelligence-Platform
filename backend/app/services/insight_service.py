from sqlalchemy.orm import Session

from app.database.insight_crud import (
    create_insight,
    get_active_insight_by_type,
    get_active_insights,
    get_insight_by_id,
    get_insights,
    get_latest_insight,
    resolve_insight,
    resolve_other_active_insights,
    update_insight,
)

from app.services.root_cause_service import (
    RootCauseService,
)


class InsightNotFoundException(
    Exception
):
    pass


class InsightService:

    @staticmethod
    def evaluate_metric(
        db: Session,
        metric,
        *,
        alerts=None,
        anomaly=None,
    ):

        diagnosis = (
            RootCauseService.analyze(
                metric,
                alerts=alerts,
                anomaly=anomaly,
            )
        )

        # No problem currently detected.
        if diagnosis is None:

            resolve_other_active_insights(
                db,
                server_name=
                    metric.server_name,
            )

            return None

        insight_type = (
            diagnosis["insight_type"]
        )

        # Resolve previous insight types
        # if diagnosis has changed.
        resolve_other_active_insights(
            db,
            server_name=
                metric.server_name,
            keep_type=insight_type,
        )

        existing = (
            get_active_insight_by_type(
                db,
                server_name=
                    metric.server_name,

                insight_type=
                    insight_type,
            )
        )

        evidence = "\n".join(
            diagnosis["evidence"]
        )

        anomaly_id = (
            anomaly.id
            if anomaly
            else None
        )

        if existing:

            return update_insight(
                db,
                existing,

                metric_id=
                    metric.id,

                anomaly_id=
                    anomaly_id,

                timestamp=
                    metric.timestamp,

                severity=
                    diagnosis[
                        "severity"
                    ],

                confidence=
                    diagnosis[
                        "confidence"
                    ],

                title=
                    diagnosis[
                        "title"
                    ],

                summary=
                    diagnosis[
                        "summary"
                    ],

                evidence=
                    evidence,

                recommendation=
                    diagnosis[
                        "recommendation"
                    ],
            )

        return create_insight(
            db,

            metric_id=
                metric.id,

            anomaly_id=
                anomaly_id,

            timestamp=
                metric.timestamp,

            server_name=
                metric.server_name,

            insight_type=
                insight_type,

            severity=
                diagnosis["severity"],

            confidence=
                diagnosis[
                    "confidence"
                ],

            title=
                diagnosis["title"],

            summary=
                diagnosis["summary"],

            evidence=
                evidence,

            recommendation=
                diagnosis[
                    "recommendation"
                ],
        )

    @staticmethod
    def list_insights(
        db: Session,
        *,
        limit: int = 100,
        offset: int = 0,
        resolved: bool | None = None,
    ):

        return get_insights(
            db,
            limit=limit,
            offset=offset,
            resolved=resolved,
        )

    @staticmethod
    def active_insights(
        db: Session,
        *,
        limit: int = 100,
    ):

        return get_active_insights(
            db,
            limit=limit,
        )

    @staticmethod
    def latest(
        db: Session,
    ):

        return get_latest_insight(
            db
        )

    @staticmethod
    def resolve(
        db: Session,
        insight_id: int,
    ):

        insight = get_insight_by_id(
            db,
            insight_id,
        )

        if insight is None:

            raise (
                InsightNotFoundException()
            )

        return resolve_insight(
            db,
            insight,
        )