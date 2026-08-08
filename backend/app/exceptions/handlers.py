from fastapi import Request
from fastapi.responses import JSONResponse

from app.exceptions.custom_exceptions import MetricNotFoundException


async def metric_not_found_handler(
    request: Request,
    exc: MetricNotFoundException
):

    return JSONResponse(

        status_code=404,

        content={

            "success": False,

            "message": "Metric not found",

            "metric_id": exc.metric_id

        }

    )