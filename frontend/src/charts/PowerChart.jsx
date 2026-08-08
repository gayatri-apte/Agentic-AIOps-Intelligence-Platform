import MetricLineChart from "./MetricLineChart";

function PowerChart({ data }) {
  return (
    <MetricLineChart
      title="Power Consumption"
      subtitle="Server energy usage over time"
      icon="⚡"
      data={data}
      unit="W"
      yAxisDomain={[0, "auto"]}
      lines={[
        {
          dataKey: "power_consumed_watts",
          name: "Power Consumed",
          stroke: "#f59e0b",
        },
      ]}
    />
  );
}

export default PowerChart;