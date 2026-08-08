const alertIconMap = {
  cpu_temperature: "🌡️",
  power_consumption: "⚡",
  fan_speed: "🌀",
  server_health: "🖥️",
};


function AlertsPanel({
  alerts = [],
  onAcknowledge,
  onResolve,
  actionAlertId = null,
}) {
  const safeAlerts = Array.isArray(alerts)
    ? alerts
    : [];

  return (
    <section className="alerts-panel">
      <div className="section-header">
        <div>
          <p className="section-eyebrow">
            Monitoring
          </p>

          <h2>Active Alerts</h2>

          <span>
            Alerts detected and stored by the
            backend monitoring engine.
          </span>
        </div>

        <div
          className={
            safeAlerts.length > 0
              ? "alerts-count alerts-count-active"
              : "alerts-count"
          }
        >
          {safeAlerts.length} active
        </div>
      </div>

      {safeAlerts.length === 0 ? (
        <div className="alerts-empty">
          <div className="alerts-empty-icon">
            ✓
          </div>

          <div>
            <h3>No active alerts</h3>

            <p>
              All monitored values are within
              configured operating limits.
            </p>
          </div>
        </div>
      ) : (
        <div className="alerts-list">
          {safeAlerts.map((alert) => {
            const actionPending =
              actionAlertId === alert.id;

            return (
              <article
                key={alert.id}
                className={
                  `alert-item ` +
                  `alert-item-${alert.severity}`
                }
              >
                <div className="alert-item-icon">
                  {alertIconMap[
                    alert.alert_type
                  ] ?? "!"}
                </div>

                <div className="alert-item-content">
                  <div className="alert-item-title-row">
                    <h3>{alert.title}</h3>

                    <span
                      className={
                        `alert-severity ` +
                        `alert-severity-${alert.severity}`
                      }
                    >
                      {alert.severity}
                    </span>
                  </div>

                  <p>{alert.message}</p>

                  <div className="alert-meta">
                    <span>
                      {alert.server_name}
                    </span>

                    <span>
                      {new Date(
                        alert.timestamp
                      ).toLocaleString()}
                    </span>
                  </div>

                  <div className="alert-actions">
                    <button
                      type="button"
                      className="alert-action-button"
                      disabled={
                        alert.acknowledged
                        || actionPending
                      }
                      onClick={() =>
                        onAcknowledge(alert.id)
                      }
                    >
                      {alert.acknowledged
                        ? "Acknowledged"
                        : "Acknowledge"}
                    </button>

                    <button
                      type="button"
                      className={
                        "alert-action-button " +
                        "alert-resolve-button"
                      }
                      disabled={actionPending}
                      onClick={() =>
                        onResolve(alert.id)
                      }
                    >
                      {actionPending
                        ? "Processing..."
                        : "Resolve"}
                    </button>
                  </div>
                </div>
              </article>
            );
          })}
        </div>
      )}
    </section>
  );
}


export default AlertsPanel;