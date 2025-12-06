import React from 'react';
import {
  AlertCircle, CheckCircle2, AlertTriangle, Info, Lightbulb, Copy
} from 'lucide-react';

function ComplianceReport({ report }) {
  const getSeverityIcon = (severity) => {
    switch (severity) {
      case 'CRITICAL':
        return <AlertCircle size={20} className="severity-critical" />;
      case 'WARNING':
        return <AlertTriangle size={20} className="severity-warning" />;
      case 'INFO':
        return <Info size={20} className="severity-info" />;
      default:
        return null;
    }
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'CRITICAL':
        return '#dc2626';
      case 'WARNING':
        return '#f59e0b';
      case 'INFO':
        return '#3b82f6';
      default:
        return '#6b7280';
    }
  };

  const getStatusIcon = (status) => {
    if (status === 'PASS') {
      return <CheckCircle2 size={48} className="status-pass" />;
    } else if (status === 'FAIL') {
      return <AlertCircle size={48} className="status-fail" />;
    } else {
      return <AlertTriangle size={48} className="status-review" />;
    }
  };

  const isBatchReport = !!report.batch;

  if (isBatchReport) {
    return (
      <div className="compliance-report batch-report">
        <h2>Batch Processing Results</h2>
        <div className="batch-summary">
          <p>Batch: {report.batch.batch_name}</p>
          <p>Total Items: {report.batch.total}</p>
        </div>
        <div className="batch-items">
          {report.batch.reports.map((r, idx) => (
            <div key={idx} className="batch-item">
              <ComplianceReport report={r} />
            </div>
          ))}
        </div>
      </div>
    );
  }

  const data = report;
  const criticalCount = data.violations.filter(v => v.severity === 'CRITICAL').length;
  const warningCount = data.violations.filter(v => v.severity === 'WARNING').length;
  const infoCount = data.violations.filter(v => v.severity === 'INFO').length;

  return (
    <div className="compliance-report">
      {/* Test Mode Notice */}
      {data.image_analysis && data.image_analysis.compliance_summary && 
       data.image_analysis.compliance_summary.includes('MOCK') && (
        <div className="test-mode-notice">
          <Info size={18} />
          <div>
            <strong>ℹ️ Test Mode</strong>
            <p>This result uses a mock response due to API quota. Visit "How This Works" for details on the four-metric system.</p>
          </div>
        </div>
      )}

      {/* Compliance Score Card */}
      <div className={`score-card score-${data.status.toLowerCase()}`}>
        <div className="score-visual">
          {getStatusIcon(data.status)}
        </div>
        <div className="score-details">
          <h3>Compliance Score</h3>
          <div className="score-value">{data.compliance_score.toFixed(1)}%</div>
          <div className="score-status">{data.status}</div>
          <p className="score-description">{data.text_summary}</p>
        </div>
        <div className="score-breakdown">
          <div className="breakdown-item critical">
            <div className="count">{criticalCount}</div>
            <div className="label">Critical</div>
          </div>
          <div className="breakdown-item warning">
            <div className="count">{warningCount}</div>
            <div className="label">Warnings</div>
          </div>
          <div className="breakdown-item info">
            <div className="count">{infoCount}</div>
            <div className="label">Info</div>
          </div>
        </div>
      </div>

      {/* Recommended Actions */}
      {data.recommended_actions.length > 0 && (
        <div className="recommendations-section">
          <h3>
            <Lightbulb size={20} />
            Recommended Actions
          </h3>
          <ul className="recommendations-list">
            {data.recommended_actions.map((action, idx) => (
              <li key={idx}>{action}</li>
            ))}
          </ul>
        </div>
      )}

      {/* Violations Details */}
      {data.violations.length > 0 && (
        <div className="violations-section">
          <h3>Violations ({data.violations.length})</h3>
          <div className="violations-list">
            {data.violations.map((violation, idx) => (
              <div key={idx} className={`violation-card ${violation.severity.toLowerCase()}`}>
                <div className="violation-header">
                  <div className="violation-icon">
                    {getSeverityIcon(violation.severity)}
                  </div>
                  <div className="violation-title">
                    <h4>{violation.category}</h4>
                    <span className="severity-badge">{violation.severity}</span>
                  </div>
                </div>

                <div className="violation-details">
                  <div className="detail-item">
                    <strong>Policy Reference:</strong>
                    <p>{violation.policy_reference}</p>
                  </div>

                  <div className="detail-item">
                    <strong>Issue:</strong>
                    <p>{violation.violation_description}</p>
                  </div>

                  {violation.offending_text && (
                    <div className="detail-item">
                      <strong>Problematic Text:</strong>
                      <div className="code-block">
                        "{violation.offending_text}"
                      </div>
                    </div>
                  )}

                  <div className="detail-item">
                    <strong>Suggested Fix:</strong>
                    <p className="suggestion">{violation.suggested_fix}</p>
                  </div>

                  <div className="detail-item">
                    <strong>Confidence:</strong>
                    <div className="confidence-bar">
                      <div
                        className="confidence-fill"
                        style={{ width: `${violation.confidence * 100}%` }}
                      />
                      <span>{(violation.confidence * 100).toFixed(0)}%</span>
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {data.violations.length === 0 && (
        <div className="success-message">
          <CheckCircle2 size={40} />
          <h3>No violations detected!</h3>
          <p>This ad copy is compliant with all policies for {data.product_category} on {data.platform}.</p>
        </div>
      )}

      {/* Image Analysis - Four Strict Metrics */}
      {data.image_analysis && (
        <div className="image-analysis-section">
          <h3>Vision AI - Four Compliance Metrics</h3>
          <div className="image-analysis-content">
            {/* Description */}
            {data.image_analysis.description && (
              <div className="detail-item">
                <strong>Image Description:</strong>
                <p>{data.image_analysis.description}</p>
              </div>
            )}
            
            {/* Four Metrics */}
            {data.image_analysis.metrics && (
              <div className="metrics-grid">
                <div className="metric-card">
                  <strong>Respect Country Law Symbols</strong>
                  <div className={`metric-value ${data.image_analysis.metrics.respect_country_law_symbols?.toLowerCase()}`}>
                    {data.image_analysis.metrics.respect_country_law_symbols || 'N/A'}
                  </div>
                  {data.image_analysis.explanations?.respect_country_law_symbols && (
                    <p className="metric-explanation">{data.image_analysis.explanations.respect_country_law_symbols}</p>
                  )}
                </div>
                
                <div className="metric-card">
                  <strong>Respect Religion & Culture</strong>
                  <div className={`metric-value ${data.image_analysis.metrics.respect_religion_culture_values?.toLowerCase()}`}>
                    {data.image_analysis.metrics.respect_religion_culture_values || 'N/A'}
                  </div>
                  {data.image_analysis.explanations?.respect_religion_culture_values && (
                    <p className="metric-explanation">{data.image_analysis.explanations.respect_religion_culture_values}</p>
                  )}
                </div>
                
                <div className="metric-card">
                  <strong>Profanity, Obscenity & Sexual Content</strong>
                  <div className={`metric-value ${data.image_analysis.metrics.profanity_obscenity_sexual_content?.toLowerCase()}`}>
                    {data.image_analysis.metrics.profanity_obscenity_sexual_content || 'N/A'}
                  </div>
                  {data.image_analysis.explanations?.profanity_obscenity_sexual_content && (
                    <p className="metric-explanation">{data.image_analysis.explanations.profanity_obscenity_sexual_content}</p>
                  )}
                </div>
                
                <div className="metric-card">
                  <strong>Crime, Violence & Morbidity</strong>
                  <div className={`metric-value ${data.image_analysis.metrics.crime_violence_morbidity_disturbing?.toLowerCase()}`}>
                    {data.image_analysis.metrics.crime_violence_morbidity_disturbing || 'N/A'}
                  </div>
                  {data.image_analysis.explanations?.crime_violence_morbidity_disturbing && (
                    <p className="metric-explanation">{data.image_analysis.explanations.crime_violence_morbidity_disturbing}</p>
                  )}
                </div>
              </div>
            )}
            
            {/* OCR Text */}
            {data.image_analysis.ocr_text && (
              <div className="detail-item">
                <strong>Extracted Text (OCR):</strong>
                <p>{data.image_analysis.ocr_text}</p>
              </div>
            )}
            
            {/* Compliance Summary */}
            {data.image_analysis.compliance_summary && (
              <div className="detail-item">
                <strong>Compliance Summary:</strong>
                <p>{data.image_analysis.compliance_summary}</p>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Meta Information */}
      <div className="meta-info">
        <div className="meta-item">
          <strong>Submission ID:</strong>
          <code>{data.submission_id}</code>
        </div>
        <div className="meta-item">
          <strong>Timestamp:</strong>
          <span>{new Date(data.timestamp).toLocaleString()}</span>
        </div>
        <div className="meta-item">
          <strong>Platform:</strong>
          <span>{data.platform}</span>
        </div>
        <div className="meta-item">
          <strong>Category:</strong>
          <span>{data.product_category}</span>
        </div>
      </div>
    </div>
  );
}

export default ComplianceReport;
