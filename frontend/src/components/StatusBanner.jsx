const STATUS_CONTENT = {
    healthy: {
      label: "System Healthy",
      description:
        "All monitored metrics are within normal operating limits.",
      icon: "✓",
    },
  
    warning: {
      label: "System Warning",
      description:
        "One or more metrics require attention.",
      icon: "!",
    },
  
    critical: {
      label: "Critical Condition",
      description:
        "Immediate investigation is recommended.",
      icon: "⚠",
    },
  };
  
  function StatusBanner({
    status = "healthy",
    lastUpdated,
    countdown,
    refreshing,
  }) {
    const content =
      STATUS_CONTENT[status] ??
      STATUS_CONTENT.healthy;
  
    return (
      <section
        className={`status-banner status-banner-${status}`}
      >
        <div className="status-banner-main">
          <div className="status-banner-icon">
            {content.icon}
          </div>
  
          <div>
            <span className="status-banner-label">
              Overall status
            </span>
  
            <h2>{content.label}</h2>
  
            <p>{content.description}</p>
          </div>
        </div>
  
        <div className="status-banner-details">
          <div className="status-detail">
            <span>Monitoring</span>
  
            <strong className="live-label">
              <span className="live-label-dot" />
              LIVE
            </strong>
          </div>
  
          <div className="status-detail">
            <span>Last refresh</span>
  
            <strong>
              {lastUpdated
                ? lastUpdated.toLocaleTimeString()
                : "Waiting"}
            </strong>
          </div>
  
          <div className="status-detail">
            <span>Next refresh</span>
  
            <strong>
              {refreshing
                ? "Fetching..."
                : `${countdown}s`}
            </strong>
          </div>
        </div>
      </section>
    );
  }
  
  export default StatusBanner;