class RootCauseService:

    @staticmethod
    def analyze(
        metric,
        alerts=None,
        anomaly=None,
    ) -> dict | None:

        alerts = alerts or []

        cpu = metric.cpu1_temp_c
        intake = metric.intake_temp_c
        fan = metric.fan1_rpm
        power = (
            metric.power_consumed_watts
        )

        evidence = []

        alert_types = {
            alert.alert_type
            for alert in alerts
            if alert is not None
        }

        # --------------------------------
        # CASE 1: Cooling degradation
        # --------------------------------

        if (
            cpu is not None
            and fan is not None
            and cpu >= 65
            and fan < 1500
        ):

            evidence.append(
                f"CPU temperature is "
                f"{cpu} °C."
            )

            evidence.append(
                f"Fan speed is only "
                f"{fan} RPM."
            )

            if (
                "cpu_temperature"
                in alert_types
            ):
                evidence.append(
                    "CPU temperature alert "
                    "is currently active."
                )

            if anomaly:
                evidence.append(
                    "Telemetry anomaly was "
                    "detected by the anomaly "
                    "engine."
                )

            return {
                "insight_type":
                    "cooling_degradation",

                "severity":
                    "critical",

                "confidence":
                    0.92,

                "title":
                    "Possible Cooling "
                    "Performance Degradation",

                "summary":
                    (
                        "CPU temperature is "
                        "elevated while fan "
                        "speed is unusually low. "
                        "This combination may "
                        "indicate reduced cooling "
                        "performance."
                    ),

                "evidence":
                    evidence,

                "recommendation":
                    (
                        "Inspect the CPU cooling "
                        "system, verify fan "
                        "operation, check airflow, "
                        "and inspect for blocked "
                        "vents or thermal issues."
                    ),
            }

        # --------------------------------
        # CASE 2: Sustained high workload
        # --------------------------------

        if (
            cpu is not None
            and power is not None
            and cpu >= 65
            and power >= 500
        ):

            evidence.extend([
                (
                    f"CPU temperature is "
                    f"{cpu} °C."
                ),
                (
                    f"Power consumption is "
                    f"{power} W."
                ),
            ])

            if fan is not None:
                evidence.append(
                    f"Fan speed is "
                    f"{fan} RPM."
                )

            if anomaly:
                evidence.append(
                    "The current telemetry "
                    "pattern was classified as "
                    "anomalous."
                )

            return {
                "insight_type":
                    "high_workload",

                "severity":
                    "warning",

                "confidence":
                    0.87,

                "title":
                    "Possible Sustained "
                    "High Workload",

                "summary":
                    (
                        "High CPU temperature "
                        "and increased power "
                        "consumption suggest that "
                        "the server may be under "
                        "a sustained computational "
                        "load."
                    ),

                "evidence":
                    evidence,

                "recommendation":
                    (
                        "Review current workloads, "
                        "running services, CPU "
                        "utilization, and recent "
                        "application activity."
                    ),
            }

        # --------------------------------
        # CASE 3: Power anomaly
        # --------------------------------

        if (
            power is not None
            and cpu is not None
            and power >= 550
            and cpu < 55
        ):

            evidence.extend([
                (
                    f"Power consumption is "
                    f"{power} W."
                ),
                (
                    f"CPU temperature remains "
                    f"at {cpu} °C."
                ),
            ])

            if anomaly:
                evidence.append(
                    "Isolation Forest or "
                    "statistical detection "
                    "identified unusual behavior."
                )

            return {
                "insight_type":
                    "power_anomaly",

                "severity":
                    "warning",

                "confidence":
                    0.81,

                "title":
                    "Unusual Power "
                    "Consumption Pattern",

                "summary":
                    (
                        "Power usage is high "
                        "without a corresponding "
                        "increase in CPU "
                        "temperature."
                    ),

                "evidence":
                    evidence,

                "recommendation":
                    (
                        "Inspect power telemetry, "
                        "peripheral activity, "
                        "hardware state, and "
                        "background workloads."
                    ),
            }

        # --------------------------------
        # CASE 4: ML anomaly
        # --------------------------------

        if anomaly:

            evidence.append(
                (
                    "Anomaly score: "
                    f"{anomaly.anomaly_score:.3f}"
                )
            )

            evidence.append(
                (
                    "Detection method: "
                    f"{anomaly.detection_method}"
                )
            )

            if cpu is not None:
                evidence.append(
                    f"CPU temperature: "
                    f"{cpu} °C."
                )

            if power is not None:
                evidence.append(
                    f"Power consumption: "
                    f"{power} W."
                )

            if fan is not None:
                evidence.append(
                    f"Fan speed: "
                    f"{fan} RPM."
                )

            confidence = min(
                0.65
                + anomaly.anomaly_score
                * 0.3,
                0.95,
            )

            return {
                "insight_type":
                    "telemetry_anomaly",

                "severity":
                    (
                        "critical"
                        if anomaly.anomaly_score
                        >= 0.7
                        else "warning"
                    ),

                "confidence":
                    round(
                        confidence,
                        3,
                    ),

                "title":
                    "Unusual Infrastructure "
                    "Telemetry Pattern",

                "summary":
                    (
                        "The anomaly detection "
                        "engine identified a "
                        "telemetry pattern that "
                        "differs from recent "
                        "historical behavior."
                    ),

                "evidence":
                    evidence,

                "recommendation":
                    (
                        "Review recent telemetry "
                        "changes and monitor the "
                        "server for repeated or "
                        "increasing anomalies."
                    ),
            }

        # --------------------------------
        # CASE 5: Alert-only diagnosis
        # --------------------------------

        if alerts:

            alert_titles = [
                alert.title
                for alert in alerts
                if alert is not None
            ]

            evidence.extend(
                alert_titles
            )

            return {
                "insight_type":
                    "active_alert_condition",

                "severity":
                    (
                        "critical"
                        if any(
                            alert.severity
                            == "critical"
                            for alert in alerts
                        )
                        else "warning"
                    ),

                "confidence":
                    0.70,

                "title":
                    "Infrastructure Alert "
                    "Requires Attention",

                "summary":
                    (
                        "One or more monitoring "
                        "thresholds are currently "
                        "outside normal limits."
                    ),

                "evidence":
                    evidence,

                "recommendation":
                    (
                        "Review the active alert "
                        "details and monitor the "
                        "affected telemetry "
                        "values."
                    ),
            }

        return None