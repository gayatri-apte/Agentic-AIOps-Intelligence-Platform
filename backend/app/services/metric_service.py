from sqlalchemy.orm import Session
from app.exceptions.custom_exceptions import MetricNotFoundException

from app.database.crud import (
    get_latest_metric,
    get_metric_by_id,
    get_metric_history,
    get_servers,
    filter_metrics,
)

class MetricService:

    @staticmethod
    def latest(db: Session):

        return get_latest_metric(db)


    @staticmethod
    def history(
        db: Session,
        limit,
        offset
    ):

        return get_metric_history(
            db,
            limit,
            offset
        )


    @staticmethod
    def metric(
        db: Session,
        metric_id
    ):
        metric= get_metric_by_id(
            db,
            metric_id
        )

        if metric is None:
            raise MetricNotFoundException(metric_id)
        return metric


    @staticmethod
    def servers(
        db: Session
    ):

        return get_servers(db)


    @staticmethod
    def filter(

        db,

        **kwargs

    ):

        return filter_metrics(

            db=db,

            **kwargs #it means accept any no.of keywords.

        )