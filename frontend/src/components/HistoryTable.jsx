import {
    useEffect,
    useMemo,
    useState,
  } from "react";
  
  import HealthBadge from "./HealthBadge";
  
  import {
    formatDateTime,
  } from "../utils/formatMetrics";
  
  const DEFAULT_PAGE_SIZE = 10;
  
  function HistoryTable({
    metrics = [],
    pageSize = DEFAULT_PAGE_SIZE,
  }) {
    const safeMetrics = Array.isArray(metrics)
      ? metrics
      : [];
  
    const [currentPage, setCurrentPage] =
      useState(1);
  
    const totalPages = Math.max(
      1,
      Math.ceil(
        safeMetrics.length / pageSize
      )
    );
  
    useEffect(() => {
      setCurrentPage(1);
    }, [safeMetrics.length, pageSize]);
  
    useEffect(() => {
      if (currentPage > totalPages) {
        setCurrentPage(totalPages);
      }
    }, [currentPage, totalPages]);
  
    const visibleMetrics = useMemo(() => {
      const startIndex =
        (currentPage - 1) * pageSize;
  
      return safeMetrics.slice(
        startIndex,
        startIndex + pageSize
      );
    }, [
      safeMetrics,
      currentPage,
      pageSize,
    ]);
  
    const startRecord =
      safeMetrics.length === 0
        ? 0
        : (currentPage - 1) * pageSize + 1;
  
    const endRecord = Math.min(
      currentPage * pageSize,
      safeMetrics.length
    );
  
    if (safeMetrics.length === 0) {
      return (
        <div className="history-empty-state">
          <div className="history-empty-icon">
            📭
          </div>
  
          <h3>No matching telemetry records</h3>
  
          <p>
            Change the search or health filter to view
            records.
          </p>
        </div>
      );
    }
  
    return (
      <div className="history-table-card">
        <div className="history-table-scroll">
          <table className="history-table">
            <thead>
              <tr>
                <th>Timestamp</th>
                <th>Server</th>
                <th>CPU Temp</th>
                <th>Intake Temp</th>
                <th>Fan</th>
                <th>Power</th>
                <th>Health</th>
              </tr>
            </thead>
  
            <tbody>
              {visibleMetrics.map(
                (metric, index) => {
                  const cpuTemperature =
                    metric.cpu1_temp_c ??
                    metric.cpu_temp;
  
                  const fanSpeed =
                    metric.fan1_rpm ??
                    metric.fan_speed;
  
                  const power =
                    metric.power_consumed_watts ??
                    metric.power_draw;
  
                  return (
                    <tr
                      key={
                        metric.id ??
                        `${metric.timestamp}-${index}`
                      }
                    >
                      <td>
                        {formatDateTime(
                          metric.timestamp
                        )}
                      </td>
  
                      <td className="table-server-name">
                        {metric.server_name ?? "N/A"}
                      </td>
  
                      <td>
                        {cpuTemperature != null
                          ? `${cpuTemperature} °C`
                          : "N/A"}
                      </td>
  
                      <td>
                        {metric.intake_temp_c != null
                          ? `${metric.intake_temp_c} °C`
                          : "N/A"}
                      </td>
  
                      <td>
                        {fanSpeed != null
                          ? `${fanSpeed} RPM`
                          : "N/A"}
                      </td>
  
                      <td>
                        {power != null
                          ? `${power} W`
                          : "N/A"}
                      </td>
  
                      <td>
                        <HealthBadge
                          health={metric.health}
                        />
                      </td>
                    </tr>
                  );
                }
              )}
            </tbody>
          </table>
        </div>
  
        <div className="table-pagination">
          <span>
            Showing {startRecord}–{endRecord} of{" "}
            {safeMetrics.length}
          </span>
  
          <div className="pagination-controls">
            <button
              type="button"
              className="pagination-button"
              onClick={() =>
                setCurrentPage((page) =>
                  Math.max(1, page - 1)
                )
              }
              disabled={currentPage === 1}
            >
              Previous
            </button>
  
            <span className="pagination-page">
              Page {currentPage} of {totalPages}
            </span>
  
            <button
              type="button"
              className="pagination-button"
              onClick={() =>
                setCurrentPage((page) =>
                  Math.min(
                    totalPages,
                    page + 1
                  )
                )
              }
              disabled={
                currentPage === totalPages
              }
            >
              Next
            </button>
          </div>
        </div>
      </div>
    );
  }
  
  export default HistoryTable;