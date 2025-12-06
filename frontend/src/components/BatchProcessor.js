import React, { useState } from 'react';
import { Upload, Trash2 } from 'lucide-react';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function BatchProcessor({ onSubmit, loading, report }) {
  const [submissions, setSubmissions] = useState([
    { marketing_copy: '', platform: 'META', product_category: 'WEIGHT_LOSS', image_url: '' }
  ]);
  const [batchName, setBatchName] = useState('Batch Check - ' + new Date().toLocaleDateString());

  const handleAddSubmission = () => {
    setSubmissions([
      ...submissions,
      { marketing_copy: '', platform: 'META', product_category: 'WEIGHT_LOSS', image_url: '' }
    ]);
  };

  const handleRemoveSubmission = (idx) => {
    setSubmissions(submissions.filter((_, i) => i !== idx));
  };

  const handleSubmissionChange = (idx, field, value) => {
    const updated = [...submissions];
    updated[idx][field] = value;
    setSubmissions(updated);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    const validSubmissions = submissions.filter(s => s.marketing_copy.trim());
    if (validSubmissions.length === 0) {
      alert('Please fill in at least one submission with marketing copy');
      return;
    }

    onSubmit({
      name: batchName,
      submissions: validSubmissions
    });
  };

  return (
    <div className="batch-processor">
      <div className="batch-header">
        <h2>Batch Ad Processing</h2>
        <p>Submit multiple ads for simultaneous compliance checking</p>
      </div>

      <form onSubmit={handleSubmit} className="batch-form">
        <div className="form-section">
          <label>Batch Name</label>
          <input
            type="text"
            value={batchName}
            onChange={(e) => setBatchName(e.target.value)}
            disabled={loading}
          />
        </div>

        <div className="submissions-container">
          {submissions.map((submission, idx) => (
            <div key={idx} className="submission-card">
              <div className="submission-header">
                <span className="submission-number">Ad #{idx + 1}</span>
                {submissions.length > 1 && (
                  <button
                    type="button"
                    onClick={() => handleRemoveSubmission(idx)}
                    className="remove-button"
                    disabled={loading}
                  >
                    <Trash2 size={16} />
                  </button>
                )}
              </div>

              <div className="submission-content">
                <textarea
                  value={submission.marketing_copy}
                  onChange={(e) => handleSubmissionChange(idx, 'marketing_copy', e.target.value)}
                  placeholder="Marketing copy..."
                  rows={4}
                  disabled={loading}
                />

                <div className="submission-row">
                  <select
                    value={submission.platform}
                    onChange={(e) => handleSubmissionChange(idx, 'platform', e.target.value)}
                    disabled={loading}
                  >
                    <option value="META">Meta/Facebook</option>
                    <option value="FACEBOOK">Facebook</option>
                    <option value="INSTAGRAM">Instagram</option>
                    <option value="GOOGLE_ADS">Google Ads</option>
                    <option value="TIKTOK">TikTok</option>
                  </select>

                  <select
                    value={submission.product_category}
                    onChange={(e) => handleSubmissionChange(idx, 'product_category', e.target.value)}
                    disabled={loading}
                  >
                    <option value="ED">Erectile Dysfunction</option>
                    <option value="WEIGHT_LOSS">Weight Loss</option>
                    <option value="HAIR_LOSS">Hair Loss</option>
                    <option value="SKIN_CARE">Skin Care</option>
                  </select>
                </div>

                <input
                  type="url"
                  value={submission.image_url}
                  onChange={(e) => handleSubmissionChange(idx, 'image_url', e.target.value)}
                  placeholder="Image URL (optional)"
                  disabled={loading}
                />
              </div>
            </div>
          ))}
        </div>

        <button
          type="button"
          onClick={handleAddSubmission}
          className="add-submission-button"
          disabled={loading}
        >
          + Add Another Ad
        </button>

        <button
          type="submit"
          disabled={loading}
          className="submit-button"
        >
          <Upload size={18} />
          {loading ? `Processing ${submissions.length} ads...` : `Check ${submissions.length} Ad(s)`}
        </button>
      </form>

      {report && (
        <div className="batch-results">
          <h3>Batch Results Summary</h3>
          {/* Results will be displayed by parent component */}
        </div>
      )}
    </div>
  );
}

export default BatchProcessor;
