from fastapi import FastAPI
from app.api.metrics import router as metrics_router
from app.exceptions.handlers import metric_not_found_handler
from app.exceptions.custom_exceptions import MetricNotFoundException
from fastapi.middleware.cors import CORSMiddleware
from app.api.alerts import (
    router as alerts_router,
)
from app.api.reports import (
    router as reports_router,
)
from app.api.anomalies import (
    router as anomalies_router,
)
from app.api.insights import (
    router as insights_router,
)


app = FastAPI(
    title="Agentic AIOps Platform",
    description="""
AI-powered Server Monitoring Platform built on top of the Redfish API.

Features:
- Redfish Telemetry Collection
- Historical Metrics Storage
- AI-based Anomaly Detection
- Predictive Failure Detection
- Agentic AI Remediation
""",
    version="1.0.0",
    contact={
        "name":"Gayatri Apte",
        "email":"xyz@gmail.com"
    },
    

)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Agentic AIOps Platform",
        "version": "1.0.0",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
#Register your API Router
app.include_router(metrics_router)

#Register handler for exceptions
app.add_exception_handler(

    MetricNotFoundException,

    metric_not_found_handler

)
app.include_router(alerts_router)
app.include_router(reports_router)
app.include_router(
    anomalies_router
)
app.include_router(
    insights_router
)