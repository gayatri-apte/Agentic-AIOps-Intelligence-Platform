import {
  useCallback,
  useEffect,
  useMemo,
  useState,
} from "react";

import {
  getLatestMetric,
  getMetricHistory,
} from "../api/metrics";

import {
  acknowledgeAlert,
  getActiveAlerts,
  resolveAlert,
} from "../api/alerts";

import StatusBanner from "../components/StatusBanner";
import SummaryGrid from "../components/SummaryGrid";
import MetricGrid from "../components/MetricGrid";
import ServerInfo from "../components/ServerInfo";
import AlertsPanel from "../components/AlertsPanel";
import DashboardToolbar from "../components/DashboardToolbar";
import HistoryTable from "../components/HistoryTable";

import TemperatureChart from "../charts/TemperatureChart";
import PowerChart from "../charts/PowerChart";
import FanChart from "../charts/FanChart";
import {
  getActiveAnomalies,
  resolveAnomaly,
} from "../api/anomalies";

import AnomalyPanel
  from "../components/AnomalyPanel";

import "../styles/anomalies.css";

import {
  getActiveInsights,
  resolveInsight,
} from "../api/insights";

import AIInsightsPanel
  from "../components/AIInsightsPanel";

import "../styles/insights.css";

import {
  prepareChartData,
} from "../utils/formatMetrics";

import {
  getOverallStatus,
} from "../utils/alertUtils";

import {
  exportMetricsAsCsv,
  exportMetricsAsJson,
} from "../utils/exportUtils";

import "../styles/dashboard.css";
import "../styles/components.css";
import "../styles/charts.css";
import "../styles/history.css";

const REFRESH_INTERVAL_SECONDS = 10;
const REFRESH_INTERVAL_MS =
  REFRESH_INTERVAL_SECONDS * 1000;

function Dashboard() {
  const [metric, setMetric] = useState(null);
  const [history, setHistory] = useState([]);

  const [backendAlerts, setBackendAlerts] =
    useState([]);

  const [actionAlertId, setActionAlertId] =
    useState(null);

  const [
    activeAnomalies,
    setActiveAnomalies,
  ] = useState([]);

  const [
    resolvingAnomalyId,
    setResolvingAnomalyId,
  ] = useState(null);

  const [
    activeInsights,
    setActiveInsights,
  ] = useState([]);

  const [
    resolvingInsightId,
    setResolvingInsightId,
  ] = useState(null);

  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] =
    useState(false);

  const [error, setError] = useState("");

  const [lastUpdated, setLastUpdated] =
    useState(null);

  const [countdown, setCountdown] = useState(
    REFRESH_INTERVAL_SECONDS
  );

  const [searchValue, setSearchValue] =
    useState("");

  const [healthFilter, setHealthFilter] =
    useState("all");

  const loadDashboardData = useCallback(
    async ({ initialLoad = false } = {}) => {
      try {
        if (initialLoad) {
          setLoading(true);
        } else {
          setRefreshing(true);
        }

        setError("");

        const [
          latestMetric,
          historyResponse,
          activeAlertsResponse,
        ] = await Promise.all([
          getLatestMetric(),

          getMetricHistory({
            limit: 50,
            offset: 0,
          }),

          getActiveAlerts({
            limit: 100,
          }),
        ]);

        const safeHistory =
          Array.isArray(historyResponse)
            ? historyResponse
            : historyResponse?.metrics ?? [];

        const safeAlerts =
          Array.isArray(activeAlertsResponse)
            ? activeAlertsResponse
            : [];

        setMetric(latestMetric);
        setHistory(safeHistory);
        setBackendAlerts(safeAlerts);

        let anomalyResponse = [];

        try {
          anomalyResponse =
            await getActiveAnomalies({
              limit: 100,
            });
        } catch (anomalyError) {
          console.error(
            "Unable to fetch anomalies:",
            anomalyError
          );
        }

        setActiveAnomalies(
          Array.isArray(anomalyResponse)
            ? anomalyResponse
            : []
        );

        let insightResponse = [];

        try {
          insightResponse =
            await getActiveInsights({
              limit: 100,
            });
        } catch (insightError) {
          console.error(
            "Unable to fetch AI insights:",
            insightError
          );
        }

        setActiveInsights(
          Array.isArray(insightResponse)
            ? insightResponse
            : []
        );

        setLastUpdated(new Date());
        setCountdown(
          REFRESH_INTERVAL_SECONDS
        );
      } catch (requestError) {
        console.error(requestError);

        setError(
          requestError.message ||
            "Unable to load monitoring data."
        );
      } finally {
        setLoading(false);
        setRefreshing(false);
      }
    },
    []
  );

  useEffect(() => {
    loadDashboardData({
      initialLoad: true,
    });

    const refreshInterval =
      window.setInterval(() => {
        loadDashboardData();
      }, REFRESH_INTERVAL_MS);

    return () => {
      window.clearInterval(refreshInterval);
    };
  }, [loadDashboardData]);

  useEffect(() => {
    const countdownInterval =
      window.setInterval(() => {
        setCountdown((currentValue) => {
          if (currentValue <= 1) {
            return REFRESH_INTERVAL_SECONDS;
          }

          return currentValue - 1;
        });
      }, 1000);

    return () => {
      window.clearInterval(
        countdownInterval
      );
    };
  }, []);

  const chartData = useMemo(
    () => prepareChartData(history),
    [history]
  );

  const overallStatus = useMemo(
    () =>
      getOverallStatus(
        backendAlerts.map((alert) => ({
          severity: alert.severity,
        }))
      ),
    [backendAlerts]
  );

  const filteredHistory = useMemo(() => {
    const normalizedSearch =
      searchValue.trim().toLowerCase();

    return history.filter((record) => {
      const health = String(
        record.health ?? ""
      ).toLowerCase();

      const matchesHealth =
        healthFilter === "all" ||
        health.includes(healthFilter);

      const searchableContent = [
        record.server_name,
        record.timestamp,
        record.manufacturer,
        record.model,
        record.health,
      ]
        .filter(Boolean)
        .join(" ")
        .toLowerCase();

      const matchesSearch =
        normalizedSearch === "" ||
        searchableContent.includes(
          normalizedSearch
        );

      return (
        matchesHealth && matchesSearch
      );
    });
  }, [
    history,
    healthFilter,
    searchValue,
  ]);

  const refreshActiveAlerts =
    useCallback(async () => {
      const activeAlerts =
        await getActiveAlerts({
          limit: 100,
        });

      setBackendAlerts(
        Array.isArray(activeAlerts)
          ? activeAlerts
          : []
      );
    }, []);

  const handleAcknowledgeAlert = async (
    alertId
  ) => {
    try {
      setActionAlertId(alertId);
      setError("");

      await acknowledgeAlert(alertId);
      await refreshActiveAlerts();
    } catch (requestError) {
      console.error(requestError);

      setError(
        requestError.message ||
          "Unable to acknowledge alert."
      );
    } finally {
      setActionAlertId(null);
    }
  };

  const handleResolveAlert = async (
    alertId
  ) => {
    try {
      setActionAlertId(alertId);
      setError("");

      await resolveAlert(alertId);
      await refreshActiveAlerts();
    } catch (requestError) {
      console.error(requestError);

      setError(
        requestError.message ||
          "Unable to resolve alert."
      );
    } finally {
      setActionAlertId(null);
    }
  };

  const handleResolveAnomaly =
    async (anomalyId) => {
      try {
        setResolvingAnomalyId(
          anomalyId
        );

        await resolveAnomaly(
          anomalyId
        );

        const response =
          await getActiveAnomalies({
            limit: 100,
          });

        setActiveAnomalies(
          Array.isArray(response)
            ? response
            : []
        );
      } catch (error) {
        console.error(
          "Unable to resolve anomaly:",
          error
        );
      } finally {
        setResolvingAnomalyId(
          null
        );
      }
    };

  const handleResolveInsight =
    async (insightId) => {
      try {
        setResolvingInsightId(
          insightId
        );

        await resolveInsight(
          insightId
        );

        const response =
          await getActiveInsights({
            limit: 100,
          });

        setActiveInsights(
          Array.isArray(response)
            ? response
            : []
        );
      } catch (error) {
        console.error(
          "Unable to resolve insight:",
          error
        );
      } finally {
        setResolvingInsightId(
          null
        );
      }
    };

  if (loading) {
    return (
      <main className="dashboard-state">
        <div className="loading-spinner" />

        <h2>Loading dashboard</h2>

        <p>
          Fetching the latest server telemetry
          and active alerts...
        </p>
      </main>
    );
  }

  if (error && !metric) {
    return (
      <main className="dashboard-state">
        <div className="error-state-icon">
          !
        </div>

        <h2>Unable to load dashboard</h2>

        <p>{error}</p>

        <button
          type="button"
          className="primary-button"
          onClick={() =>
            loadDashboardData({
              initialLoad: true,
            })
          }
        >
          Try Again
        </button>
      </main>
    );
  }

  return (
    <main className="dashboard-container">
      <section className="dashboard-hero">
        <div>
          <p className="dashboard-eyebrow">
            Agentic AIOps Platform
          </p>

          <h1>
            Server Health Dashboard
          </h1>

          <p className="dashboard-description">
            Monitor thermal performance,
            power usage, cooling activity,
            backend-managed alerts, health
            states, and telemetry history in
            real time.
          </p>
        </div>
      </section>

      {error && (
        <div className="dashboard-warning">
          <strong>
            Connection warning:
          </strong>

          {error}

          <span>
            Existing data is still being
            displayed.
          </span>
        </div>
      )}

      <StatusBanner
        status={overallStatus}
        lastUpdated={lastUpdated}
        countdown={countdown}
        refreshing={refreshing}
      />

      <SummaryGrid
        metric={metric}
        alerts={backendAlerts}
        historyCount={history.length}
      />

      <MetricGrid metric={metric} />

      <ServerInfo metric={metric} />

      <AlertsPanel
        alerts={backendAlerts}
        onAcknowledge={
          handleAcknowledgeAlert
        }
        onResolve={
          handleResolveAlert
        }
        actionAlertId={actionAlertId}
      />

      <AnomalyPanel
        anomalies={activeAnomalies}
        onResolve={
          handleResolveAnomaly
        }
        resolvingId={
          resolvingAnomalyId
        }
      />

      <AIInsightsPanel
        insights={activeInsights}
        onResolve={
          handleResolveInsight
        }
        resolvingId={
          resolvingInsightId
        }
      />

      <section className="dashboard-section">
        <div className="section-header">
          <div>
            <p className="section-eyebrow">
              Analytics
            </p>

            <h2>Live Metric Trends</h2>

            <span>
              Historical telemetry refreshes
              every 10 seconds.
            </span>
          </div>

          <div className="section-record-count">
            {history.length} records
          </div>
        </div>

        <div className="charts-grid">
          <TemperatureChart
            data={chartData}
          />

          <PowerChart data={chartData} />

          <FanChart data={chartData} />
        </div>
      </section>

      <section className="dashboard-section">
        <div className="section-header">
          <div>
            <p className="section-eyebrow">
              Telemetry
            </p>

            <h2>Recent Records</h2>

            <span>
              Latest measurements stored in
              PostgreSQL.
            </span>
          </div>
        </div>

        <DashboardToolbar
          searchValue={searchValue}
          onSearchChange={setSearchValue}
          healthFilter={healthFilter}
          onHealthFilterChange={
            setHealthFilter
          }
          resultCount={
            filteredHistory.length
          }
          onExportCsv={() =>
            exportMetricsAsCsv(
              filteredHistory
            )
          }
          onExportJson={() =>
            exportMetricsAsJson(
              filteredHistory
            )
          }
        />

        <HistoryTable
          metrics={filteredHistory}
          pageSize={10}
        />
      </section>
    </main>
  );
}

export default Dashboard;