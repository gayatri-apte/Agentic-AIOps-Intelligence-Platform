function AlertHistoryTable({
    alerts = [],
    actionAlertId = null,
    onAcknowledge,
    onResolve,
  }) {
    const safeAlerts = Array.isArray(alerts)
      ? alerts
      : [];
  
    if (safeAlerts.length === 0) {
      return (
        <div className="alerts-page-empty">
          <div className="alerts-page-empty-icon">
            ✓
          </div>
  
          <h3>No alerts found</h3>
  
          <p>
            No alerts match the selected filters.
          </p>
        </div>
      );
    }
  
    return (
      <div className="alert-history-card">
        <div className="alert-history-scroll">
          <table className="alert-history-table">
            <thead>
              <tr>
                <th>Time</th>
                <th>Server</th>
                <th>Type</th>
                <th>Severity</th>
                <th>Message</th>
                <th>Status</th>
                <th>Actions</th>
              </tr>
            </thead>
  
            <tbody>
              {safeAlerts.map((alert) => {
                const processing =
                  actionAlertId === alert.id;
  
                return (
                  <tr key={alert.id}>
                    <td>
                      {new Date(
                        alert.timestamp
                      ).toLocaleString()}
                    </td>
  
                    <td className="alert-server-name">
                      {alert.server_name}
                    </td>
  
                    <td>
                      {alert.alert_type
                        ?.replaceAll("_", " ")}
                    </td>
  
                    <td>
                      <span
                        className={
                          `alert-severity ` +
                          `alert-severity-${alert.severity}`
                        }
                      >
                        {alert.severity}
                      </span>
                    </td>
  
                    <td>
                      <strong>{alert.title}</strong>
  
                      <p className="alert-table-message">
                        {alert.message}
                      </p>
                    </td>
  
                    <td>
                      {alert.resolved ? (
                        <span className="alert-status resolved">
                          Resolved
                        </span>
                      ) : alert.acknowledged ? (
                        <span className="alert-status acknowledged">
                          Acknowledged
                        </span>
                      ) : (
                        <span className="alert-status active">
                          Active
                        </span>
                      )}
                    </td>
  
                    <td>
                      <div className="alert-table-actions">
                        <button
                          type="button"
                          className="alert-action-button"
                          disabled={
                            processing ||
                            alert.acknowledged ||
                            alert.resolved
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
                          className="alert-action-button alert-resolve-button"
                          disabled={
                            processing ||
                            alert.resolved
                          }
                          onClick={() =>
                            onResolve(alert.id)
                          }
                        >
                          {processing
                            ? "Processing..."
                            : alert.resolved
                              ? "Resolved"
                              : "Resolve"}
                        </button>
                      </div>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    );
  }
  
  export default AlertHistoryTable;