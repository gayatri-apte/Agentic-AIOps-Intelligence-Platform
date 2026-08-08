from datetime import datetime

from pydantic import BaseModel


class TelemetryReportResponse(BaseModel):
    generated_at: datetime
    hours: int

    total_records: int
    server_count: int

    average_cpu_temp_c: float | None
    maximum_cpu_temp_c: float | None
    minimum_cpu_temp_c: float | None

    average_power_watts: float | None
    maximum_power_watts: float | None
    minimum_power_watts: float | None

    average_fan_rpm: float | None
    maximum_fan_rpm: float | None
    minimum_fan_rpm: float | None

    healthy_records: int
    warning_records: int
    critical_records: int

    active_alerts: int
    critical_alerts: int