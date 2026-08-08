function DashboardToolbar({
    searchValue,
    onSearchChange,
    healthFilter,
    onHealthFilterChange,
    onExportCsv,
    onExportJson,
    resultCount,
  }) {
    return (
      <div className="dashboard-toolbar">
        <div className="toolbar-filters">
          <label className="toolbar-field">
            <span>Search records</span>
  
            <input
              type="search"
              value={searchValue}
              onChange={(event) =>
                onSearchChange(event.target.value)
              }
              placeholder="Search server or timestamp"
            />
          </label>
  
          <label className="toolbar-field">
            <span>Health</span>
  
            <select
              value={healthFilter}
              onChange={(event) =>
                onHealthFilterChange(
                  event.target.value
                )
              }
            >
              <option value="all">
                All health states
              </option>
  
              <option value="ok">OK</option>
              <option value="warning">
                Warning
              </option>
              <option value="critical">
                Critical
              </option>
            </select>
          </label>
        </div>
  
        <div className="toolbar-actions">
          <span className="toolbar-result-count">
            {resultCount} matching records
          </span>
  
          <button
            type="button"
            className="secondary-button"
            onClick={onExportCsv}
            disabled={resultCount === 0}
          >
            Export CSV
          </button>
  
          <button
            type="button"
            className="secondary-button"
            onClick={onExportJson}
            disabled={resultCount === 0}
          >
            Export JSON
          </button>
        </div>
      </div>
    );
  }
  
  export default DashboardToolbar;