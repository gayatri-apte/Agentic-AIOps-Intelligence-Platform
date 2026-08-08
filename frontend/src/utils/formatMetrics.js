export const toNumber = (value) => {
    if (value === null || value === undefined || value === "") {
      return null;
    }
  
    const number = Number(value);
  
    return Number.isNaN(number) ? null : number;
  };
  
  export const formatChartTime = (timestamp) => {
    if (!timestamp) {
      return "N/A";
    }
  
    const date = new Date(timestamp);
  
    if (Number.isNaN(date.getTime())) {
      return timestamp;
    }
  
    return date.toLocaleTimeString([], {
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
    });
  };
  
  export const formatDateTime = (timestamp) => {
    if (!timestamp) {
      return "N/A";
    }
  
    const date = new Date(timestamp);
  
    if (Number.isNaN(date.getTime())) {
      return timestamp;
    }
  
    return date.toLocaleString();
  };
  
  export const prepareChartData = (metrics = []) => {
    if (!Array.isArray(metrics)) {
      return [];
    }
  
    return [...metrics]
      .sort(
        (first, second) =>
          new Date(first.timestamp) - new Date(second.timestamp)
      )
      .map((metric) => ({
        ...metric,
        chartTime: formatChartTime(metric.timestamp),
        fullTime: formatDateTime(metric.timestamp),
  
        cpu1_temp_c: toNumber(
          metric.cpu1_temp_c ?? metric.cpu_temp
        ),
  
        intake_temp_c: toNumber(metric.intake_temp_c),
  
        power_consumed_watts: toNumber(
          metric.power_consumed_watts ?? metric.power_draw
        ),
  
        fan1_rpm: toNumber(
          metric.fan1_rpm ?? metric.fan_speed
        ),
  
        fan2_rpm: toNumber(metric.fan2_rpm),
  
        total_memory_gib: toNumber(
          metric.total_memory_gib ??
            metric.memory_gib ??
            metric.memory
        ),
      }));
  };
  
  export const getTemperatureStatus = (temperature) => {
    const value = toNumber(temperature);
  
    if (value === null) {
      return "unknown";
    }
  
    if (value >= 80) {
      return "critical";
    }
  
    if (value >= 65) {
      return "warning";
    }
  
    return "normal";
  };
  
  export const getPowerStatus = (power) => {
    const value = toNumber(power);
  
    if (value === null) {
      return "unknown";
    }
  
    if (value >= 650) {
      return "critical";
    }
  
    if (value >= 500) {
      return "warning";
    }
  
    return "normal";
  };
  
  export const getFanStatus = (rpm) => {
    const value = toNumber(rpm);
  
    if (value === null) {
      return "unknown";
    }
  
    if (value < 800) {
      return "critical";
    }
  
    if (value < 1400) {
      return "warning";
    }
  
    return "normal";
  };