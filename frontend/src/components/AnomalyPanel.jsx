function AnomalyPanel({
    anomalies = [],
    onResolve,
    resolvingId = null,
  }) {
  
    const safeAnomalies =
      Array.isArray(anomalies)
        ? anomalies
        : [];
  
    return (
      <section className="anomaly-panel">
  
        <div className="section-header">
  
          <div>
  
            <p className="section-eyebrow">
              AI Monitoring
            </p>
  
            <h2>
              Detected Anomalies
            </h2>
  
            <span>
              Statistical and Isolation
              Forest based telemetry
              detection.
            </span>
  
          </div>
  
          <div className="anomaly-count">
            {safeAnomalies.length}
            {" "}
            active
          </div>
  
        </div>
  
  
        {safeAnomalies.length === 0 ? (
  
          <div className="anomaly-empty">
  
            <div className="anomaly-empty-icon">
              ✓
            </div>
  
            <div>
  
              <h3>
                No anomalies detected
              </h3>
  
              <p>
                Recent telemetry patterns
                appear normal.
              </p>
  
            </div>
  
          </div>
  
        ) : (
  
          <div className="anomaly-list">
  
            {safeAnomalies.map(
              (anomaly) => (
  
                <article
                  key={anomaly.id}
                  className="anomaly-card"
                >
  
                  <div className="anomaly-card-top">
  
                    <div>
  
                      <span className="anomaly-label">
                        Anomaly detected
                      </span>
  
                      <h3>
                        {anomaly.server_name}
                      </h3>
  
                    </div>
  
  
                    <div className="anomaly-score">
                      {Math.round(
                        anomaly.anomaly_score
                        * 100
                      )}
                      %
                    </div>
  
                  </div>
  
  
                  <p className="anomaly-reason">
                    {anomaly.reason}
                  </p>
  
  
                  <div className="anomaly-meta">
  
                    <span>
                      Method:
                      {" "}
                      {anomaly
                        .detection_method
                        .replaceAll(
                          "_",
                          " "
                        )}
                    </span>
  
                    <span>
                      {new Date(
                        anomaly.timestamp
                      ).toLocaleString()}
                    </span>
  
                  </div>
  
  
                  <button
                    type="button"
                    className="secondary-button"
                    disabled={
                      resolvingId
                      === anomaly.id
                    }
                    onClick={() =>
                      onResolve(
                        anomaly.id
                      )
                    }
                  >
                    {resolvingId
                      === anomaly.id
                      ? "Resolving..."
                      : "Resolve"}
                  </button>
  
                </article>
  
              )
            )}
  
          </div>
  
        )}
  
      </section>
    );
  }
  
  export default AnomalyPanel;