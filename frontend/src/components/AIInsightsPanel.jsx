function AIInsightsPanel({
    insights = [],
    onResolve,
    resolvingId = null,
  }) {
  
    const safeInsights =
      Array.isArray(insights)
        ? insights
        : [];
  
    return (
      <section className="ai-insights-panel">
  
        <div className="section-header">
  
          <div>
  
            <p className="section-eyebrow">
              Intelligence
            </p>
  
            <h2>
              AI Infrastructure Insights
            </h2>
  
            <span>
              Correlated analysis of
              telemetry, alerts, and
              anomaly-detection results.
            </span>
  
          </div>
  
          <div className="ai-insight-count">
            {safeInsights.length}
            {" "}
            active
          </div>
  
        </div>
  
  
        {safeInsights.length === 0 ? (
  
          <div className="ai-insight-empty">
  
            <div className="ai-insight-empty-icon">
              ✨
            </div>
  
            <div>
  
              <h3>
                No infrastructure issues
                identified
              </h3>
  
              <p>
                Current telemetry does not
                indicate a correlated
                infrastructure problem.
              </p>
  
            </div>
  
          </div>
  
        ) : (
  
          <div className="ai-insight-list">
  
            {safeInsights.map(
              (insight) => {
  
                const evidence =
                  insight.evidence
                    ? insight.evidence
                        .split("\n")
                        .filter(Boolean)
                    : [];
  
                const confidence =
                  Math.round(
                    insight.confidence
                    * 100
                  );
  
                return (
  
                  <article
                    key={insight.id}
                    className={
                      `ai-insight-card ` +
                      `ai-insight-${insight.severity}`
                    }
                  >
  
                    <div className="ai-insight-header">
  
                      <div>
  
                        <span className="ai-insight-label">
                          ✨ Infrastructure
                          Intelligence
                        </span>
  
                        <h3>
                          {insight.title}
                        </h3>
  
                      </div>
  
  
                      <div className="ai-confidence">
  
                        <strong>
                          {confidence}%
                        </strong>
  
                        <span>
                          Confidence
                        </span>
  
                      </div>
  
                    </div>
  
  
                    <p className="ai-insight-summary">
                      {insight.summary}
                    </p>
  
  
                    <div className="ai-insight-details">
  
                      <div>
  
                        <span>
                          Server
                        </span>
  
                        <strong>
                          {insight.server_name}
                        </strong>
  
                      </div>
  
  
                      <div>
  
                        <span>
                          Severity
                        </span>
  
                        <strong
                          className={
                            `ai-severity ` +
                            `ai-severity-${insight.severity}`
                          }
                        >
                          {insight.severity}
                        </strong>
  
                      </div>
  
  
                      <div>
  
                        <span>
                          Diagnosis
                        </span>
  
                        <strong>
                          {insight.insight_type
                            .replaceAll(
                              "_",
                              " "
                            )}
                        </strong>
  
                      </div>
  
                    </div>
  
  
                    {evidence.length > 0 && (
  
                      <div className="ai-evidence">
  
                        <h4>
                          Evidence
                        </h4>
  
                        <ul>
  
                          {evidence.map(
                            (
                              item,
                              index
                            ) => (
  
                              <li
                                key={index}
                              >
                                {item}
                              </li>
  
                            )
                          )}
  
                        </ul>
  
                      </div>
  
                    )}
  
  
                    <div className="ai-recommendation">
  
                      <span>
                        Recommended Action
                      </span>
  
                      <p>
                        {
                          insight
                            .recommendation
                        }
                      </p>
  
                    </div>
  
  
                    <div className="ai-insight-footer">
  
                      <span>
                        {new Date(
                          insight.timestamp
                        ).toLocaleString()}
                      </span>
  
                      <button
                        type="button"
                        className="secondary-button"
                        disabled={
                          resolvingId
                          === insight.id
                        }
                        onClick={() =>
                          onResolve(
                            insight.id
                          )
                        }
                      >
                        {resolvingId
                          === insight.id
                          ? "Resolving..."
                          : "Resolve Insight"}
                      </button>
  
                    </div>
  
                  </article>
  
                );
  
              }
            )}
  
          </div>
  
        )}
  
      </section>
    );
  }
  
  export default AIInsightsPanel;