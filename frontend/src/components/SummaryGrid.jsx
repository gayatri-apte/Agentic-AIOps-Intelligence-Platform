import SummaryCard from "./SummaryCard";

function SummaryGrid({
  metric,
  alerts = [],
  historyCount = 0,
}) {
  const criticalCount = alerts.filter(
    (alert) => alert.severity === "critical"
  ).length;

  const warningCount = alerts.filter(
    (alert) => alert.severity === "warning"
  ).length;

  const isHealthy =
    criticalCount === 0 &&
    warningCount === 0;

  return (
    <section className="summary-grid">
      <SummaryCard
        label="Monitored Servers"
        value={metric ? 1 : 0}
        icon="🖥️"
        status="neutral"
        description="Connected infrastructure"
      />

      <SummaryCard
        label="Healthy"
        value={isHealthy && metric ? 1 : 0}
        icon="✓"
        status="healthy"
        description="Servers operating normally"
      />

      <SummaryCard
        label="Warnings"
        value={warningCount}
        icon="!"
        status={
          warningCount > 0
            ? "warning"
            : "neutral"
        }
        description="Threshold warnings"
      />

      <SummaryCard
        label="Critical"
        value={criticalCount}
        icon="⚠"
        status={
          criticalCount > 0
            ? "critical"
            : "neutral"
        }
        description={`${historyCount} records loaded`}
      />
    </section>
  );
}

export default SummaryGrid;