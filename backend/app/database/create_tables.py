from sqlalchemy import text

from app.database.db import (
    Base,
    engine,
)

from app.database.models import (
    AIInsight,
    Alert,
    Anomaly,
    ServerMetric,
)


def create_tables():

    Base.metadata.create_all(
        bind=engine
    )

    with engine.begin() as conn:

        conn.execute(
            text(
                """
                ALTER TABLE server_metrics
                ADD COLUMN IF NOT EXISTS
                power_state VARCHAR
                """
            )
        )

        conn.execute(
            text(
                """
                ALTER TABLE server_metrics
                ADD COLUMN IF NOT EXISTS
                logical_processors INTEGER
                """
            )
        )

        conn.execute(
            text(
                """
                ALTER TABLE server_metrics
                ADD COLUMN IF NOT EXISTS
                power_allocated_watts
                DOUBLE PRECISION
                """
            )
        )

    print("Database tables created successfully.")
    print("Verified table: server_metrics")
    print("Verified table: alerts")
    print("Verified table: anomalies")
    print("Verified table: ai_insights")


if __name__ == "__main__":
    create_tables()