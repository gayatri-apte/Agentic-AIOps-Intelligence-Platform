import {
    useCallback,
    useEffect,
    useMemo,
    useState,
  } from "react";
  
  import {
    acknowledgeAlert,
    getAlertHistory,
    resolveAlert,
  } from "../api/alerts";
  
  import AlertHistoryTable from "../components/AlertHistoryTable";
  
  import "../styles/alerts-page.css";
  
  function AlertsPage() {
    const [alerts, setAlerts] = useState([]);
    const [severity, setSeverity] = useState("all");
    const [status, setStatus] = useState("all");
    const [searchValue, setSearchValue] =
      useState("");
  
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");
    const [actionAlertId, setActionAlertId] =
      useState(null);
  
    const loadAlerts = useCallback(async () => {
      try {
        setLoading(true);
        setError("");
  
        const filters = {
          limit: 200,
          offset: 0,
        };
  
        if (severity !== "all") {
          filters.severity = severity;
        }
  
        if (status === "active") {
          filters.resolved = false;
        }
  
        if (status === "resolved") {
          filters.resolved = true;
        }
  
        if (status === "acknowledged") {
          filters.acknowledged = true;
          filters.resolved = false;
        }
  
        const response = await getAlertHistory(
          filters
        );
  
        setAlerts(
          Array.isArray(response)
            ? response
            : []
        );
      } catch (requestError) {
        console.error(requestError);
  
        setError(
          requestError.message ||
            "Unable to load alerts."
        );
      } finally {
        setLoading(false);
      }
    }, [
      severity,
      status,
    ]);
  
    useEffect(() => {
      loadAlerts();
    }, [loadAlerts]);
  
    const filteredAlerts = useMemo(() => {
      const search =
        searchValue.trim().toLowerCase();
  
      if (!search) {
        return alerts;
      }
  
      return alerts.filter((alert) => {
        const content = [
          alert.server_name,
          alert.alert_type,
          alert.severity,
          alert.title,
          alert.message,
        ]
          .filter(Boolean)
          .join(" ")
          .toLowerCase();
  
        return content.includes(search);
      });
    }, [
      alerts,
      searchValue,
    ]);
  
    const statistics = useMemo(() => {
      return {
        total: alerts.length,
  
        active: alerts.filter(
          (alert) => !alert.resolved
        ).length,
  
        acknowledged: alerts.filter(
          (alert) =>
            alert.acknowledged &&
            !alert.resolved
        ).length,
  
        resolved: alerts.filter(
          (alert) => alert.resolved
        ).length,
  
        critical: alerts.filter(
          (alert) =>
            alert.severity === "critical"
        ).length,
      };
    }, [alerts]);
  
    const handleAcknowledge = async (
      alertId
    ) => {
      try {
        setActionAlertId(alertId);
        setError("");
  
        await acknowledgeAlert(alertId);
        await loadAlerts();
      } catch (requestError) {
        console.error(requestError);
  
        setError(
          "Unable to acknowledge alert."
        );
      } finally {
        setActionAlertId(null);
      }
    };
  
    const handleResolve = async (
      alertId
    ) => {
      try {
        setActionAlertId(alertId);
        setError("");
  
        await resolveAlert(alertId);
        await loadAlerts();
      } catch (requestError) {
        console.error(requestError);
  
        setError(
          "Unable to resolve alert."
        );
      } finally {
        setActionAlertId(null);
      }
    };
  
    return (
      <main className="dashboard-container">
        <section className="dashboard-hero">
          <div>
            <p className="dashboard-eyebrow">
              Incident Management
            </p>
  
            <h1>Alerts</h1>
  
            <p className="dashboard-description">
              Review active, acknowledged, and
              resolved server monitoring alerts.
            </p>
          </div>
        </section>
  
        {error && (
          <div className="dashboard-warning">
            <strong>Alert error:</strong>
            {error}
          </div>
        )}
  
        <section className="alert-statistics-grid">
          <article className="alert-stat-card">
            <span>Total</span>
            <strong>{statistics.total}</strong>
          </article>
  
          <article className="alert-stat-card">
            <span>Active</span>
            <strong>{statistics.active}</strong>
          </article>
  
          <article className="alert-stat-card">
            <span>Acknowledged</span>
            <strong>
              {statistics.acknowledged}
            </strong>
          </article>
  
          <article className="alert-stat-card">
            <span>Resolved</span>
            <strong>{statistics.resolved}</strong>
          </article>
  
          <article className="alert-stat-card critical">
            <span>Critical</span>
            <strong>{statistics.critical}</strong>
          </article>
        </section>
  
        <section className="alerts-page-toolbar">
          <label>
            <span>Search</span>
  
            <input
              type="search"
              value={searchValue}
              onChange={(event) =>
                setSearchValue(
                  event.target.value
                )
              }
              placeholder="Search alert or server"
            />
          </label>
  
          <label>
            <span>Severity</span>
  
            <select
              value={severity}
              onChange={(event) =>
                setSeverity(event.target.value)
              }
            >
              <option value="all">
                All severities
              </option>
  
              <option value="warning">
                Warning
              </option>
  
              <option value="critical">
                Critical
              </option>
            </select>
          </label>
  
          <label>
            <span>Status</span>
  
            <select
              value={status}
              onChange={(event) =>
                setStatus(event.target.value)
              }
            >
              <option value="all">
                All statuses
              </option>
  
              <option value="active">
                Active
              </option>
  
              <option value="acknowledged">
                Acknowledged
              </option>
  
              <option value="resolved">
                Resolved
              </option>
            </select>
          </label>
  
          <button
            type="button"
            className="secondary-button"
            onClick={loadAlerts}
          >
            Refresh
          </button>
        </section>
  
        {loading ? (
          <div className="page-loading-card">
            Loading alerts...
          </div>
        ) : (
          <AlertHistoryTable
            alerts={filteredAlerts}
            actionAlertId={actionAlertId}
            onAcknowledge={
              handleAcknowledge
            }
            onResolve={handleResolve}
          />
        )}
      </main>
    );
  }
  
  export default AlertsPage;