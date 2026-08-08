const toNumber = (value) => {
    const number = Number(value);
  
    return Number.isFinite(number) ? number : null;
  };
  
  export const DEFAULT_THRESHOLDS = {
    cpuWarning: 65,
    cpuCritical: 80,
  
    powerWarning: 500,
    powerCritical: 650,
  
    fanWarning: 1400,
    fanCritical: 800,
  };
  
  export const getMetricValues = (metric = {}) => {
    return {
      cpuTemperature: toNumber(
        metric.cpu1_temp_c ?? metric.cpu_temp
      ),
  
      powerDraw: toNumber(
        metric.power_consumed_watts ??
          metric.power_draw
      ),
  
      fanSpeed: toNumber(
        metric.fan1_rpm ?? metric.fan_speed
      ),
    };
  };
  
  export const createMetricAlerts = (
    metric,
    thresholds = DEFAULT_THRESHOLDS
  ) => {
    if (!metric) {
      return [];
    }
  
    const {
      cpuTemperature,
      powerDraw,
      fanSpeed,
    } = getMetricValues(metric);
  
    const alerts = [];
  
    if (cpuTemperature !== null) {
      if (cpuTemperature >= thresholds.cpuCritical) {
        alerts.push({
          id: "cpu-critical",
          type: "temperature",
          severity: "critical",
          title: "Critical CPU temperature",
          message: `CPU temperature is ${cpuTemperature} °C.`,
        });
      } else if (
        cpuTemperature >= thresholds.cpuWarning
      ) {
        alerts.push({
          id: "cpu-warning",
          type: "temperature",
          severity: "warning",
          title: "High CPU temperature",
          message: `CPU temperature is ${cpuTemperature} °C.`,
        });
      }
    }
  
    if (powerDraw !== null) {
      if (powerDraw >= thresholds.powerCritical) {
        alerts.push({
          id: "power-critical",
          type: "power",
          severity: "critical",
          title: "Critical power consumption",
          message: `Power consumption is ${powerDraw} W.`,
        });
      } else if (
        powerDraw >= thresholds.powerWarning
      ) {
        alerts.push({
          id: "power-warning",
          type: "power",
          severity: "warning",
          title: "High power consumption",
          message: `Power consumption is ${powerDraw} W.`,
        });
      }
    }
  
    if (fanSpeed !== null) {
      if (fanSpeed < thresholds.fanCritical) {
        alerts.push({
          id: "fan-critical",
          type: "cooling",
          severity: "critical",
          title: "Cooling system failure",
          message: `Fan speed is only ${fanSpeed} RPM.`,
        });
      } else if (fanSpeed < thresholds.fanWarning) {
        alerts.push({
          id: "fan-warning",
          type: "cooling",
          severity: "warning",
          title: "Low fan speed",
          message: `Fan speed is ${fanSpeed} RPM.`,
        });
      }
    }
  
    const health = String(
      metric.health ?? ""
    ).toLowerCase();
  
    if (
      health.includes("critical") ||
      health.includes("error")
    ) {
      alerts.push({
        id: "health-critical",
        type: "health",
        severity: "critical",
        title: "Server health is critical",
        message:
          "The Redfish health state reports a critical condition.",
      });
    } else if (health.includes("warning")) {
      alerts.push({
        id: "health-warning",
        type: "health",
        severity: "warning",
        title: "Server health warning",
        message:
          "The Redfish health state reports a warning.",
      });
    }
  
    return alerts;
  };
  
  export const getOverallStatus = (alerts = []) => {
    if (
      alerts.some(
        (alert) => alert.severity === "critical"
      )
    ) {
      return "critical";
    }
  
    if (
      alerts.some(
        (alert) => alert.severity === "warning"
      )
    ) {
      return "warning";
    }
  
    return "healthy";
  };