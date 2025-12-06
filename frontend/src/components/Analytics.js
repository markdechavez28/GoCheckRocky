import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { TrendingUp, AlertCircle } from 'lucide-react';

function Analytics({ data }) {
  if (!data) {
    return (
      <div className="analytics">
        <p>Loading analytics...</p>
      </div>
    );
  }

  // Prepare data for charts
  const severityData = Object.entries(data.severity_breakdown || {}).map(([name, value]) => ({
    name,
    value
  }));

  const violationData = Object.entries(data.most_common_violations || {})
    .sort(([, a], [, b]) => b - a)
    .slice(0, 8)
    .map(([name, value]) => ({
      name: name.replace(/_/g, ' '),
      value
    }));

  const COLORS = ['#dc2626', '#f59e0b', '#3b82f6', '#10b981'];

  return (
    <div className="analytics">
      <h2>Compliance Analytics Dashboard</h2>

      {/* Summary Stats */}
      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-value">{data.total_submissions || 0}</div>
          <div className="stat-label">Total Submissions</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{data.severity_breakdown?.CRITICAL || 0}</div>
          <div className="stat-label">Critical Issues</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{data.severity_breakdown?.WARNING || 0}</div>
          <div className="stat-label">Warnings</div>
        </div>
        <div className="stat-card">
          <div className="stat-value">{data.severity_breakdown?.INFO || 0}</div>
          <div className="stat-label">Info Items</div>
        </div>
      </div>

      {/* Charts */}
      <div className="charts-container">
        {/* Severity Distribution */}
        {severityData.length > 0 && (
          <div className="chart-card">
            <h3>
              <TrendingUp size={18} />
              Violation Severity Distribution
            </h3>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={severityData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, value }) => `${name}: ${value}`}
                  outerRadius={100}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {severityData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </div>
        )}

        {/* Most Common Violations */}
        {violationData.length > 0 && (
          <div className="chart-card">
            <h3>
              <AlertCircle size={18} />
              Most Common Violation Types
            </h3>
            <ResponsiveContainer width="100%" height={300}>
              <BarChart data={violationData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
                <YAxis />
                <Tooltip />
                <Bar dataKey="value" fill="#3b82f6" />
              </BarChart>
            </ResponsiveContainer>
          </div>
        )}
      </div>

      {/* Additional Info */}
      <div className="analytics-info">
        <h3>Key Insights</h3>
        <ul>
          {Object.entries(data.most_common_violations || {}).length === 0 ? (
            <li>No submissions recorded yet</li>
          ) : (
            <>
              <li>
                Most common violation type:
                <strong>
                  {Object.entries(data.most_common_violations || {})
                    .sort(([, a], [, b]) => b - a)[0]?.[0]
                    ?.replace(/_/g, ' ')}
                </strong>
              </li>
              <li>Total unique violation types: {Object.keys(data.most_common_violations || {}).length}</li>
              <li>Critical issues require immediate action before publishing</li>
            </>
          )}
        </ul>
      </div>
    </div>
  );
}

export default Analytics;
