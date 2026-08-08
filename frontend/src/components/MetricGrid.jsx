import MetricCard from "./MetricCard";

import {
  getFanStatus,
  getPowerStatus,
  getTemperatureStatus,
} from "../utils/formatMetrics";

function MetricGrid({ metric }) {
  if (!metric) {
    return null;
  }

  const cpuTemperature =
    metric.cpu1_temp_c ?? metric.cpu_temp;

  const power =
    metric.power_consumed_watts ?? metric.power_draw;

  const fan = metric.fan1_rpm ?? metric.fan_speed;

  const memory =
    metric.total_memory_gib ??
    metric.memory_gib ??
    metric.memory;

  return (
    <section className="metric-grid">
      <MetricCard
        title="CPU Temperature"
        value={cpuTemperature}
        unit="°C"
        icon="🌡️"
        status={getTemperatureStatus(cpuTemperature)}
        description="Current processor thermal reading"
      />

      {/* <MetricCard
        title="Memory"
        value={memory}
        unit="GiB"
        icon="💾"
        status="normal"
        description="Installed system memory"
      /> */}

      <MetricCard
        title="Power Draw"
        value={power}
        unit="W"
        icon="⚡"
        status={getPowerStatus(power)}
        description="Current server power usage"
      />

      <MetricCard
        title="Fan Speed"
        value={fan}
        unit="RPM"
        icon="🌀"
        status={getFanStatus(fan)}
        description="Primary cooling fan speed"
      />
    </section>
  );
}

export default MetricGrid;