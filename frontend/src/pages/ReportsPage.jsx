import {
    useCallback,
    useEffect,
    useState,
  } from "react";
  
  import {
    getReportSummary,
  } from "../api/reports";
  
  import ReportMetricCard from "../components/ReportMetricCard";
  
  import "../styles/reports-page.css";
  
  function ReportsPage() {
    const [hours, setHours] = useState(24);
    const [report, setReport] = useState(null);
  
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
  
    const loadReport = useCallback(async () => {
      try {
        setLoading(true);
        setError("");
  
        const response =
          await getReportSummary({
            hours,
          });
  
        setReport(response);
      } catch (requestError) {
        console.error(requestError);
  
        setError(
          requestError.message ||
            "Unable to generate report."
        );
      } finally {
        setLoading(false);
      }
    }, [hours]);
  
    useEffect(() => {
      loadReport();
    }, [loadReport]);
  
    return (
      <main className="dashboard-container">
        <section className="dashboard-hero reports-hero">
          <div>
            <p className="dashboard-eyebrow">
              Telemetry Analysis
            </p>
  
            <h1>Reports</h1>
  
            <p className="dashboard-description">
              Review aggregated infrastructure
              performance and server-health data.
            </p>
          </div>
  
          <label className="report-period-selector">
            <span>Report period</span>
  
            <select
              value={hours}
              onChange={(event) =>
                setHours(
                  Number(event.target.value)
                )
              }
            >
              <option value={1}>
                Last hour
              </option>
  
              <option value={6}>
                Last 6 hours
              </option>
  
              <option value={24}>
                Last 24 hours
              </option>
  
              <option value={168}>
                Last 7 days
              </option>
  
              <option value={720}>
                Last 30 days
              </option>
            </select>
          </label>
        </section>
  
        {error && (
          <div className="dashboard-warning">
            <strong>Report error:</strong>
            {error}
          </div>
        )}
  
        {loading ? (
          <div className="page-loading-card">
            Generating report...
          </div>
        ) : report ? (
          <>
            <section className="report-summary-banner">
              <div>
                <span>Generated</span>
  
                <strong>
                  {new Date(
                    report.generated_at
                  ).toLocaleString()}
                </strong>
              </div>
  
              <div>
                <span>Records analyzed</span>
                <strong>
                  {report.total_records}
                </strong>
              </div>
  
              <div>
                <span>Servers</span>
                <strong>
                  {report.server_count}
                </strong>
              </div>
  
              <div>
                <span>Active alerts</span>
                <strong>
                  {report.active_alerts}
                </strong>
              </div>
            </section>
  
            <section className="report-section">
              <div className="section-header">
                <div>
                  <p className="section-eyebrow">
                    Temperature
                  </p>
  
                  <h2>Thermal Summary</h2>
                </div>
              </div>
  
              <div className="report-metric-grid">
                <ReportMetricCard
                  title="Average CPU"
                  value={
                    report.average_cpu_temp_c
                  }
                  unit=" °C"
                  icon="🌡️"
                  description="Mean processor temperature"
                />
  
                <ReportMetricCard
                  title="Maximum CPU"
                  value={
                    report.maximum_cpu_temp_c
                  }
                  unit=" °C"
                  icon="↑"
                  description="Highest recorded temperature"
                />
  
                <ReportMetricCard
                  title="Minimum CPU"
                  value={
                    report.minimum_cpu_temp_c
                  }
                  unit=" °C"
                  icon="↓"
                  description="Lowest recorded temperature"
                />
              </div>
            </section>
  
            <section className="report-section">
              <div className="section-header">
                <div>
                  <p className="section-eyebrow">
                    Power
                  </p>
  
                  <h2>Power Summary</h2>
                </div>
              </div>
  
              <div className="report-metric-grid">
                <ReportMetricCard
                  title="Average Power"
                  value={
                    report.average_power_watts
                  }
                  unit=" W"
                  icon="⚡"
                  description="Mean power consumption"
                />
  
                <ReportMetricCard
                  title="Maximum Power"
                  value={
                    report.maximum_power_watts
                  }
                  unit=" W"
                  icon="↑"
                  description="Peak power consumption"
                />
  
                <ReportMetricCard
                  title="Minimum Power"
                  value={
                    report.minimum_power_watts
                  }
                  unit=" W"
                  icon="↓"
                  description="Lowest power consumption"
                />
              </div>
            </section>
  
            <section className="report-section">
              <div className="section-header">
                <div>
                  <p className="section-eyebrow">
                    Cooling
                  </p>
  
                  <h2>Fan Summary</h2>
                </div>
              </div>
  
              <div className="report-metric-grid">
                <ReportMetricCard
                  title="Average Fan"
                  value={
                    report.average_fan_rpm
                  }
                  unit=" RPM"
                  icon="🌀"
                  description="Mean fan speed"
                />
  
                <ReportMetricCard
                  title="Maximum Fan"
                  value={
                    report.maximum_fan_rpm
                  }
                  unit=" RPM"
                  icon="↑"
                  description="Highest recorded fan speed"
                />
  
                <ReportMetricCard
                  title="Minimum Fan"
                  value={
                    report.minimum_fan_rpm
                  }
                  unit=" RPM"
                  icon="↓"
                  description="Lowest recorded fan speed"
                />
              </div>
            </section>
  
            <section className="report-health-card">
              <h2>Health Summary</h2>
  
              <div className="report-health-grid">
                <div>
                  <span>Healthy records</span>
                  <strong>
                    {report.healthy_records}
                  </strong>
                </div>
  
                <div>
                  <span>Warning records</span>
                  <strong>
                    {report.warning_records}
                  </strong>
                </div>
  
                <div>
                  <span>Critical records</span>
                  <strong>
                    {report.critical_records}
                  </strong>
                </div>
  
                <div>
                  <span>Critical alerts</span>
                  <strong>
                    {report.critical_alerts}
                  </strong>
                </div>
              </div>
            </section>
          </>
        ) : null}
      </main>
    );
  }
  
  export default ReportsPage;