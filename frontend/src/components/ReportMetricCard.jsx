function ReportMetricCard({
    title,
    value,
    unit = "",
    description,
    icon,
  }) {
    return (
      <article className="report-metric-card">
        <div className="report-metric-icon">
          {icon}
        </div>
  
        <div>
          <span>{title}</span>
  
          <strong>
            {value ?? "N/A"}
            {value != null && unit && (
              <small>{unit}</small>
            )}
          </strong>
  
          <p>{description}</p>
        </div>
      </article>
    );
  }
  
  export default ReportMetricCard;