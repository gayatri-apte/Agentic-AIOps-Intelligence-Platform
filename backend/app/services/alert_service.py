from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.database.alert_crud import (
    acknowledge_alert,
    create_alert,
    get_active_alert_by_type,
    get_active_alerts,
    get_alert_by_id,
    get_alerts,
    resolve_active_alert_by_type,
    resolve_alert,
)


CPU_WARNING = 40     #65
CPU_CRITICAL = 43      #80

POWER_WARNING = 340       #500
POWER_CRITICAL = 360         #650

FAN_WARNING = 2050           #1400
FAN_CRITICAL = 1900                #800


class AlertNotFoundException(Exception):
    def __init__(self, alert_id: int):
        self.alert_id = alert_id

        super().__init__(
            f"Alert {alert_id} was not found"
        )


@dataclass
class AlertCondition:
    alert_type: str
    active: bool
    severity: str
    title: str
    message: str


class AlertService:

    @staticmethod
    def list_alerts(
        db: Session,
        *,
        limit: int = 100,
        offset: int = 0,
        severity: str | None = None,
        acknowledged: bool | None = None,
        resolved: bool | None = None,
    ):
        return get_alerts(
            db,
            limit=limit,
            offset=offset,
            severity=severity,
            acknowledged=acknowledged,
            resolved=resolved,
        )

    @staticmethod
    def active_alerts(
        db: Session,
        *,
        limit: int = 100,
    ):
        return get_active_alerts(
            db,
            limit=limit,
        )

    @staticmethod
    def acknowledge(
        db: Session,
        alert_id: int,
    ):
        alert = get_alert_by_id(
            db,
            alert_id,
        )

        if alert is None:
            raise AlertNotFoundException(
                alert_id
            )

        return acknowledge_alert(
            db,
            alert,
        )

    @staticmethod
    def resolve(
        db: Session,
        alert_id: int,
    ):
        alert = get_alert_by_id(
            db,
            alert_id,
        )

        if alert is None:
            raise AlertNotFoundException(
                alert_id
            )

        return resolve_alert(
            db,
            alert,
        )

    @staticmethod
    def evaluate_metric(
        db: Session,
        metric,
    ) -> list:
        conditions = (
            AlertService._build_conditions(
                metric
            )
        )

        processed_alerts = []

        for condition in conditions:
            if condition.active:
                alert = (
                    AlertService
                    ._create_or_update_alert(
                        db=db,
                        metric=metric,
                        condition=condition,
                    )
                )

                processed_alerts.append(
                    alert
                )
            else:
                resolve_active_alert_by_type(
                    db,
                    server_name=metric.server_name,
                    alert_type=condition.alert_type,
                )

        return processed_alerts

    @staticmethod
    def _create_or_update_alert(
        db: Session,
        metric,
        condition: AlertCondition,
    ):
        existing_alert = (
            get_active_alert_by_type(
                db,
                server_name=metric.server_name,
                alert_type=condition.alert_type,
            )
        )

        if existing_alert:
            changed = False

            if (
                existing_alert.severity
                != condition.severity
            ):
                existing_alert.severity = (
                    condition.severity
                )
                changed = True

            if (
                existing_alert.title
                != condition.title
            ):
                existing_alert.title = (
                    condition.title
                )
                changed = True

            if (
                existing_alert.message
                != condition.message
            ):
                existing_alert.message = (
                    condition.message
                )
                changed = True

            existing_alert.metric_id = metric.id
            changed = True

            if changed:
                db.commit()
                db.refresh(existing_alert)

            return existing_alert

        return create_alert(
            db,
            metric_id=metric.id,
            server_name=metric.server_name,
            alert_type=condition.alert_type,
            severity=condition.severity,
            title=condition.title,
            message=condition.message,
        )

    @staticmethod
    def _build_conditions(
        metric,
    ) -> list[AlertCondition]:
        conditions = []

        cpu_temp = metric.cpu1_temp_c

        conditions.append(
            AlertService._cpu_condition(
                cpu_temp
            )
        )

        power = metric.power_consumed_watts

        conditions.append(
            AlertService._power_condition(
                power
            )
        )

        fan_speed = metric.fan1_rpm

        conditions.append(
            AlertService._fan_condition(
                fan_speed
            )
        )

        health = str(
            metric.health or ""
        ).lower()

        conditions.append(
            AlertService._health_condition(
                health
            )
        )

        return conditions

    @staticmethod
    def _cpu_condition(
        value: float | None,
    ) -> AlertCondition:
        if (
            value is not None
            and value >= CPU_CRITICAL
        ):
            return AlertCondition(
                alert_type="cpu_temperature",
                active=True,
                severity="critical",
                title=(
                    "Critical CPU temperature"
                ),
                message=(
                    f"CPU temperature reached "
                    f"{value} °C."
                ),
            )

        if (
            value is not None
            and value >= CPU_WARNING
        ):
            return AlertCondition(
                alert_type="cpu_temperature",
                active=True,
                severity="warning",
                title="High CPU temperature",
                message=(
                    f"CPU temperature reached "
                    f"{value} °C."
                ),
            )

        return AlertCondition(
            alert_type="cpu_temperature",
            active=False,
            severity="warning",
            title="",
            message="",
        )

    @staticmethod
    def _power_condition(
        value: float | None,
    ) -> AlertCondition:
        if (
            value is not None
            and value >= POWER_CRITICAL
        ):
            return AlertCondition(
                alert_type="power_consumption",
                active=True,
                severity="critical",
                title=(
                    "Critical power consumption"
                ),
                message=(
                    f"Power consumption reached "
                    f"{value} W."
                ),
            )

        if (
            value is not None
            and value >= POWER_WARNING
        ):
            return AlertCondition(
                alert_type="power_consumption",
                active=True,
                severity="warning",
                title="High power consumption",
                message=(
                    f"Power consumption reached "
                    f"{value} W."
                ),
            )

        return AlertCondition(
            alert_type="power_consumption",
            active=False,
            severity="warning",
            title="",
            message="",
        )

    @staticmethod
    def _fan_condition(
        value: float | None,
    ) -> AlertCondition:
        if (
            value is not None
            and value < FAN_CRITICAL
        ):
            return AlertCondition(
                alert_type="fan_speed",
                active=True,
                severity="critical",
                title="Cooling system failure",
                message=(
                    f"Fan speed dropped to "
                    f"{value} RPM."
                ),
            )

        if (
            value is not None
            and value < FAN_WARNING
        ):
            return AlertCondition(
                alert_type="fan_speed",
                active=True,
                severity="warning",
                title="Low fan speed",
                message=(
                    f"Fan speed dropped to "
                    f"{value} RPM."
                ),
            )

        return AlertCondition(
            alert_type="fan_speed",
            active=False,
            severity="warning",
            title="",
            message="",
        )

    @staticmethod
    def _health_condition(
        health: str,
    ) -> AlertCondition:
        if (
            "critical" in health
            or "error" in health
        ):
            return AlertCondition(
                alert_type="server_health",
                active=True,
                severity="critical",
                title="Critical server health",
                message=(
                    "Redfish reported a critical "
                    "server health state."
                ),
            )

        if "warning" in health:
            return AlertCondition(
                alert_type="server_health",
                active=True,
                severity="warning",
                title="Server health warning",
                message=(
                    "Redfish reported a warning "
                    "server health state."
                ),
            )

        return AlertCondition(
            alert_type="server_health",
            active=False,
            severity="warning",
            title="",
            message="",
        )