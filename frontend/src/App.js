import React, { useState, useEffect } from 'react';
import axios from 'axios';
import {
  AlertCircle, CheckCircle2, AlertTriangle, Info,
  Upload, Send, BarChart3, Loader, HelpCircle
} from 'lucide-react';
import AdForm from './components/AdForm';
import ComplianceReport from './components/ComplianceReport';
import Analytics from './components/Analytics';
import BatchProcessor from './components/BatchProcessor';
import HowItWorks from './components/HowItWorks';
import './App.css';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [activeTab, setActiveTab] = useState('single');
  const [currentReport, setCurrentReport] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [analytics, setAnalytics] = useState(null);

  useEffect(() => {
    // Fetch initial analytics
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      const response = await axios.get(`${API_BASE}/api/analytics`);
      setAnalytics(response.data.data);
    } catch (err) {
      console.error('Failed to load analytics:', err);
    }
  };

  const handleCheckAd = async (formData) => {
    setLoading(true);
    setError(null);

    try {
      const submitData = new FormData();
      submitData.append('marketing_copy', formData.marketing_copy);
      submitData.append('platform', formData.platform);
      submitData.append('product_category', formData.product_category);
      
      // Image file is OPTIONAL
      if (formData.image_file) {
        submitData.append('image', formData.image_file);
      }

      const response = await axios.post(
        `${API_BASE}/api/check-ad`,
        submitData,
        { headers: { 'Content-Type': 'multipart/form-data' } }
      );

      setCurrentReport(response.data);
      loadAnalytics();
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to check ad');
    } finally {
      setLoading(false);
    }
  };

  const handleBatchSubmit = async (batchData) => {
    setLoading(true);
    setError(null);

    try {
      const response = await axios.post(
        `${API_BASE}/api/check-batch`,
        batchData
      );
      setCurrentReport({ batch: response.data });
      loadAnalytics();
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to process batch');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <h1>GoCheckRocky</h1>
          <p>Men's Health Advertisement Compliance Checker</p>
          <div className="header-tagline">Powered by Philippines ASC Standards</div>
        </div>
      </header>

      <div className="app-container">
        <nav className="tab-nav">
          <button
            className={`tab-button ${activeTab === 'single' ? 'active' : ''}`}
            onClick={() => setActiveTab('single')}
          >
            <Send size={18} />
            Single Ad Check
          </button>
          <button
            className={`tab-button ${activeTab === 'batch' ? 'active' : ''}`}
            onClick={() => setActiveTab('batch')}
          >
            <Upload size={18} />
            Batch Processing
          </button>
          <button
            className={`tab-button ${activeTab === 'analytics' ? 'active' : ''}`}
            onClick={() => setActiveTab('analytics')}
          >
            <BarChart3 size={18} />
            Analytics
          </button>
          <button
            className={`tab-button ${activeTab === 'how' ? 'active' : ''}`}
            onClick={() => setActiveTab('how')}
          >
            <HelpCircle size={18} />
            How This Works
          </button>
        </nav>

        {error && (
          <div className="error-banner">
            <AlertCircle size={20} />
            <span>{error}</span>
            <button onClick={() => setError(null)}>×</button>
          </div>
        )}

        <main className="app-main">
          {activeTab === 'single' && (
            <div className="tab-content">
              <div className="content-row">
                <AdForm
                  onSubmit={handleCheckAd}
                  loading={loading}
                />
                {loading && (
                  <div className="loading-state">
                    <Loader className="spinning" size={40} />
                    <p>Analyzing ad compliance...</p>
                  </div>
                )}
                {currentReport && !loading && (
                  <ComplianceReport report={currentReport} />
                )}
              </div>
            </div>
          )}

          {activeTab === 'batch' && (
            <div className="tab-content">
              <BatchProcessor
                onSubmit={handleBatchSubmit}
                loading={loading}
                report={currentReport}
              />
            </div>
          )}

          {activeTab === 'analytics' && (
            <div className="tab-content">
              <Analytics data={analytics} />
            </div>
          )}

          {activeTab === 'how' && (
            <HowItWorks />
          )}
        </main>

        {/* Feature Showcase - Below main content */}
        {activeTab === 'single' && !currentReport && (
          <div className="features-section">
            <div className="features-grid">
              <div className="feature-card">
                <div className="feature-icon">🏛️</div>
                <h3>Philippines ASC Compliant</h3>
                <p>Validates against Philippine Advertising Standards Council guidelines for men's health products</p>
              </div>
              <div className="feature-card">
                <div className="feature-icon">📊</div>
                <h3>Platform-Aware Scoring</h3>
                <p>Different compliance standards for Meta, TikTok, YouTube, and other platforms</p>
              </div>
              <div className="feature-card">
                <div className="feature-icon">🔍</div>
                <h3>Category-Specific Validation</h3>
                <p>Smart analysis tailored to ED, PE, Hair Loss, Skin Care, and other categories</p>
              </div>
              <div className="feature-card">
                <div className="feature-icon">⚡</div>
                <h3>Real-time Compliance Checking</h3>
                <p>Instant feedback on your marketing copy and images</p>
              </div>
              <div className="feature-card">
                <div className="feature-icon">🤖</div>
                <h3>AI-Powered Image Analysis</h3>
                <p>Vision AI detects prohibited claims in your advertisement images</p>
              </div>
              <div className="feature-card">
                <div className="feature-icon">📋</div>
                <h3>Comprehensive Reporting</h3>
                <p>Detailed reports with actionable recommendations for improvement</p>
              </div>
            </div>
          </div>
        )}
      </div>

      <footer className="app-footer">
        <p>Healthcare Ad Compliance Gate v1.0 | Powered by AWS UE Cal</p>
      </footer>
    </div>
  );
}

export default App;
