const downloadFile = (
    content,
    filename,
    mimeType
  ) => {
    const blob = new Blob([content], {
      type: mimeType,
    });
  
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
  
    link.href = url;
    link.download = filename;
  
    document.body.appendChild(link);
    link.click();
    link.remove();
  
    URL.revokeObjectURL(url);
  };
  
  const escapeCsvValue = (value) => {
    if (value === null || value === undefined) {
      return "";
    }
  
    const stringValue = String(value);
  
    if (
      stringValue.includes(",") ||
      stringValue.includes('"') ||
      stringValue.includes("\n")
    ) {
      return `"${stringValue.replaceAll('"', '""')}"`;
    }
  
    return stringValue;
  };
  
  export const exportMetricsAsJson = (
    metrics = []
  ) => {
    const content = JSON.stringify(
      metrics,
      null,
      2
    );
  
    const timestamp = new Date()
      .toISOString()
      .replaceAll(":", "-");
  
    downloadFile(
      content,
      `telemetry-${timestamp}.json`,
      "application/json"
    );
  };
  
  export const exportMetricsAsCsv = (
    metrics = []
  ) => {
    if (!Array.isArray(metrics) || metrics.length === 0) {
      return;
    }
  
    const columns = [
      {
        header: "Timestamp",
        value: (metric) => metric.timestamp,
      },
      {
        header: "Server",
        value: (metric) => metric.server_name,
      },
      {
        header: "CPU Temperature",
        value: (metric) =>
          metric.cpu1_temp_c ?? metric.cpu_temp,
      },
      {
        header: "Intake Temperature",
        value: (metric) =>
          metric.intake_temp_c,
      },
      {
        header: "Fan Speed",
        value: (metric) =>
          metric.fan1_rpm ?? metric.fan_speed,
      },
      {
        header: "Power",
        value: (metric) =>
          metric.power_consumed_watts ??
          metric.power_draw,
      },
      {
        header: "Health",
        value: (metric) => metric.health,
      },
    ];
  
    const headerRow = columns
      .map((column) =>
        escapeCsvValue(column.header)
      )
      .join(",");
  
    const rows = metrics.map((metric) =>
      columns
        .map((column) =>
          escapeCsvValue(column.value(metric))
        )
        .join(",")
    );
  
    const csv = [headerRow, ...rows].join("\n");
  
    const timestamp = new Date()
      .toISOString()
      .replaceAll(":", "-");
  
    downloadFile(
      csv,
      `telemetry-${timestamp}.csv`,
      "text/csv;charset=utf-8"
    );
  };