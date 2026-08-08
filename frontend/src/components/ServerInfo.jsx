import HealthBadge from "./HealthBadge";

function InfoItem({ label, value }) {
  return (
    <div className="server-info-item">
      <span>{label}</span>
      <strong>{value ?? "N/A"}</strong>
    </div>
  );
}

function ServerInfo({ metric }) {
  if (!metric) {
    return null;
  }

  return (
    <section className="server-info-card">
      <div className="section-card-header">
        <div>
          <p className="section-eyebrow">Infrastructure</p>
          <h2>Server Information</h2>
        </div>

        <HealthBadge health={metric.health} />
      </div>

      <div className="server-info-grid">
        <InfoItem
          label="Server Name"
          value={metric.server_name}
        />

        <InfoItem
          label="Manufacturer"
          value={metric.manufacturer}
        />

        <InfoItem
          label="Model"
          value={metric.model}
        />

        <InfoItem
          label="Power State"
          value={metric.power_state}
        />

        <InfoItem
          label="CPU Count"
          value={metric.cpu_count}
        />

        <InfoItem
          label="Logical Processors"
          value={metric.logical_processors}
        />
      </div>
    </section>
  );
}

export default ServerInfo;