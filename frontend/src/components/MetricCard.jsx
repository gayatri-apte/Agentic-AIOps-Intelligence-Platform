function MetricCard({
    title,
    value,
    unit,
    icon,
    status = "normal",
    description,
  }) {
    return (
      <article className={`metric-card metric-card-${status}`}>
        <div className="metric-card-top">
          <div className="metric-card-icon">{icon}</div>
  
          <span className={`status-dot status-dot-${status}`} />
        </div>
  
        <div className="metric-card-content">
          <p className="metric-card-title">{title}</p>
  
          <div className="metric-card-value">
            <strong>{value ?? "N/A"}</strong>
            {unit && <span>{unit}</span>}
          </div>
  
          {description && (
            <p className="metric-card-description">
              {description}
            </p>
          )}
        </div>
      </article>
    );
  }
  
  export default MetricCard;