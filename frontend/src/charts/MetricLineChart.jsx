import {
    CartesianGrid,
    Legend,
    Line,
    LineChart,
    ResponsiveContainer,
    Tooltip,
    XAxis,
    YAxis,
  } from "recharts";
  
  function ChartTooltip({ active, payload, label, unit }) {
    if (!active || !payload || payload.length === 0) {
      return null;
    }
  
    const record = payload[0]?.payload;
  
    return (
      <div className="chart-tooltip">
        <p className="chart-tooltip-time">
          {record?.fullTime || label}
        </p>
  
        {payload.map((item) => (
          <div
            key={item.dataKey}
            className="chart-tooltip-row"
          >
            <span>{item.name}</span>
  
            <strong>
              {item.value ?? "N/A"} {unit}
            </strong>
          </div>
        ))}
      </div>
    );
  }
  
  function MetricLineChart({
    title,
    subtitle,
    icon,
    data = [],
    lines = [],
    unit,
    yAxisDomain = ["auto", "auto"],
  }) {
    const safeData = Array.isArray(data) ? data : [];
  
    return (
      <section className="chart-card">
        <div className="chart-card-header">
          <div className="chart-title-group">
            <div className="chart-icon">{icon}</div>
  
            <div>
              <h3>{title}</h3>
              <p>{subtitle}</p>
            </div>
          </div>
  
          <span className="chart-unit">{unit}</span>
        </div>
  
        {safeData.length === 0 ? (
          <div className="chart-empty-state">
            <div className="chart-empty-icon">⌁</div>
            <p>No historical data available</p>
          </div>
        ) : (
          <div className="chart-wrapper">
            <ResponsiveContainer width="100%" height="100%">
              <LineChart
                data={safeData}
                margin={{
                  top: 10,
                  right: 20,
                  left: 0,
                  bottom: 10,
                }}
              >
                <CartesianGrid
                  strokeDasharray="4 4"
                  vertical={false}
                />
  
                <XAxis
                  dataKey="chartTime"
                  tick={{ fontSize: 11 }}
                  minTickGap={30}
                  axisLine={false}
                  tickLine={false}
                />
  
                <YAxis
                  domain={yAxisDomain}
                  tick={{ fontSize: 11 }}
                  width={52}
                  axisLine={false}
                  tickLine={false}
                />
  
                <Tooltip
                  content={<ChartTooltip unit={unit} />}
                />
  
                <Legend
                  verticalAlign="top"
                  align="right"
                  height={35}
                />
  
                {lines.map((line) => (
                  <Line
                    key={line.dataKey}
                    type="monotone"
                    dataKey={line.dataKey}
                    name={line.name}
                    stroke={line.stroke}
                    strokeWidth={2.5}
                    dot={false}
                    activeDot={{ r: 5 }}
                    connectNulls
                    isAnimationActive={false}
                  />
                ))}
              </LineChart>
            </ResponsiveContainer>
          </div>
        )}
      </section>
    );
  }
  
  export default MetricLineChart;