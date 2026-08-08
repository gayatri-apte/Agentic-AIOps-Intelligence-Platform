import random

from app.collectors.telemetry import (
    TelemetryCollector,
)
from app.database.crud import save_metric
from app.database.db import SessionLocal
from app.services.alert_service import (
    AlertService,
)
from app.services.anomaly_service import (
    AnomalyService,
)
from app.services.insight_service import (
    InsightService,
)


def simulate_live_metrics(
    data: dict,
) -> dict:
    data["cpu1_temp_c"] = max(
        25,
        data["cpu1_temp_c"]
        + random.randint(-2, 2),
    )

    data["intake_temp_c"] = max(
        20,
        data["intake_temp_c"]
        + random.randint(-1, 1),
    )

    data["fan1_rpm"] = max(
        1500,
        data["fan1_rpm"]
        + random.randint(-100, 100),
    )

    data["fan2_rpm"] = max(
        1500,
        data["fan2_rpm"]
        + random.randint(-100, 100),
    )

    data["power_consumed_watts"] = max(
        150,
        data["power_consumed_watts"]
        + random.randint(-20, 20),
    )

    data["average_power_watts"] = max(
        150,
        data["average_power_watts"]
        + random.randint(-15, 15),
    )

    data["max_power_watts"] = max(
        data["power_consumed_watts"],
        data["max_power_watts"]
        + random.randint(-10, 10),
    )

    data["min_power_watts"] = max(
        100,
        data["min_power_watts"]
        + random.randint(-10, 10),
    )

    if random.random() < 0.05:
        data["cpu1_temp_c"] += 30
        data["power_consumed_watts"] += 200
        data["fan1_rpm"] = max(
            500,
            data["fan1_rpm"] - 1200,
        )

    return data


def collect_and_store():
    db = SessionLocal()

    try:
        collector = TelemetryCollector()

        data = collector.collect()

        print(
            "Before simulation:",
            data,
        )

        data = simulate_live_metrics(
            data
        )

        print(
            "After simulation:",
            data,
        )

        saved_metric = save_metric(
            db,
            data,
        )

        generated_alerts = (
            AlertService.evaluate_metric(
                db,
                saved_metric,
            )
        )

        detected_anomaly = (
            AnomalyService.evaluate_metric(
                db,
                saved_metric,
            )
        )

        generated_insight = (
            InsightService.evaluate_metric(
                db,
                saved_metric,
                alerts=generated_alerts,
                anomaly=detected_anomaly,
            )
        )

        print(
            "Metric stored:",
            data,
        )

        print(
            "Active conditions processed:",
            len(generated_alerts),
        )

        if detected_anomaly:
            print(
                "Anomaly detected:",
                detected_anomaly.id,
                detected_anomaly.anomaly_score,
            )
        else:
            print(
                "No anomaly detected."
            )

        if generated_insight:
            print(
                "AI Insight:",
                generated_insight.title,
                "| confidence:",
                generated_insight.confidence,
            )
        else:
            print(
                "No AI insight generated."
            )

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()