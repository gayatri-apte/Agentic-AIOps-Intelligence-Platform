function SummaryCard({
    label,
    value,
    icon,
    status = "neutral",
    description,
  }) {
    return (
      <article
        className={`summary-card summary-card-${status}`}
      >
        <div className="summary-card-icon">
          {icon}
        </div>
  
        <div className="summary-card-content">
          <span>{label}</span>
  
          <strong>{value}</strong>
  
          {description && (
            <p>{description}</p>
          )}
        </div>
      </article>
    );
  }
  
  export default SummaryCard;