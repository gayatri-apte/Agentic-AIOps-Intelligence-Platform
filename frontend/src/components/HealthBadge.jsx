function HealthBadge({ health }) {
    const normalizedHealth = String(
      health || "Unknown"
    ).toLowerCase();
  
    let statusClass = "unknown";
  
    if (
      normalizedHealth === "ok" ||
      normalizedHealth === "healthy"
    ) {
      statusClass = "healthy";
    } else if (
      normalizedHealth.includes("warning")
    ) {
      statusClass = "warning";
    } else if (
      normalizedHealth.includes("critical") ||
      normalizedHealth.includes("error")
    ) {
      statusClass = "critical";
    }
  
    return (
      <span className={`health-badge health-${statusClass}`}>
        <span className="health-badge-dot" />
        {health || "Unknown"}
      </span>
    );
  }
  
  export default HealthBadge;