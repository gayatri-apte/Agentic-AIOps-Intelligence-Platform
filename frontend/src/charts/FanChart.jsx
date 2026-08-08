import MetricLineChart from "./MetricLineChart";

function FanChart({ data }) {
  return (
    <MetricLineChart
      title="Cooling Performance"
      subtitle="Fan-speed trend"
      icon="🌀"
      data={data}
      unit="RPM"
      yAxisDomain={[0, "auto"]}
      lines={[
        {
          dataKey: "fan1_rpm",
          name: "Fan 1",
          stroke: "#10b981",
        },
        {
          dataKey: "fan2_rpm",
          name: "Fan 2",
          stroke: "#8b5cf6",
        },
      ]}
    />
  );
}

export default FanChart;