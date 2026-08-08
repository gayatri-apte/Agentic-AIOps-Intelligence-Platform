import MetricLineChart from "./MetricLineChart";

function TemperatureChart({ data }) {
  return (
    <MetricLineChart
      title="Temperature"
      subtitle="CPU and intake temperature trend"
      icon="🌡️"
      data={data}
      unit="°C"
      yAxisDomain={["auto", "auto"]}
      lines={[
        {
          dataKey: "cpu1_temp_c",
          name: "CPU Temperature",
          stroke: "#ef4444",
        },
        {
          dataKey: "intake_temp_c",
          name: "Intake Temperature",
          stroke: "#3b82f6",
        },
      ]}
    />
  );
}

export default TemperatureChart;