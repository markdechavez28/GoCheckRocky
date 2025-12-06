import React, { useState } from 'react';
import { Send, AlertCircle } from 'lucide-react';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function AdForm({ onSubmit, loading }) {
  const [formData, setFormData] = useState({
    marketing_copy: '',
    platform: 'META',
    product_category: 'WEIGHT_LOSS',
    image_file: null
  });
  const [imagePreview, setImagePreview] = useState(null);

  const [platforms, setPlatforms] = useState([]);
  const [categories, setCategories] = useState([]);

  React.useEffect(() => {
    // Fetch platforms and categories
    Promise.all([
      fetch(`${API_BASE}/api/platforms`).then(r => r.json()),
      fetch(`${API_BASE}/api/product-categories`).then(r => r.json())
    ]).then(([platData, catData]) => {
      console.log('Platforms:', platData);
      console.log('Categories:', catData);
      setPlatforms(platData.platforms || []);
      setCategories(catData.categories || []);
    }).catch(err => {
      console.error('Failed to fetch categories/platforms:', err);
    });
  }, []);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleImageChange = (e) => {
    const file = e.target.files[0];
    if (file) {
      // Validate file type
      const validTypes = ['image/jpeg', 'image/png', 'image/gif', 'image/webp'];
      if (!validTypes.includes(file.type)) {
        alert('Please upload a valid image file (JPG, PNG, GIF, or WebP)');
        return;
      }
      
      // Validate file size (5MB max)
      if (file.size > 5 * 1024 * 1024) {
        alert('Image file must be smaller than 5MB');
        return;
      }

      setFormData(prev => ({
        ...prev,
        image_file: file
      }));

      // Show preview
      const reader = new FileReader();
      reader.onload = (e) => {
        setImagePreview(e.target.result);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    if (!formData.marketing_copy.trim()) {
      alert('Please enter marketing copy');
      return;
    }

    onSubmit(formData);
  };

  return (
    <form onSubmit={handleSubmit} className="ad-form">
      <h2>Submit Ad for Compliance Check</h2>

      <div className="form-section">
        <label>Marketing Copy *</label>
        <textarea
          name="marketing_copy"
          value={formData.marketing_copy}
          onChange={handleChange}
          placeholder="Paste your marketing copy here... Example: 'This miracle cure will solve your hair loss problem permanently!'"
          rows={8}
          disabled={loading}
        />
        <small>{formData.marketing_copy.length} characters</small>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label>Platform *</label>
          <select
            name="platform"
            value={formData.platform}
            onChange={handleChange}
            disabled={loading}
          >
            {platforms.map(p => (
              <option key={p.id} value={p.id}>
                {p.name} (Strictness: {p.strictness}/10)
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label>Product Category *</label>
          <select
            name="product_category"
            value={formData.product_category}
            onChange={handleChange}
            disabled={loading}
          >
            {categories.map(c => (
              <option key={c.id} value={c.id}>
                {c.name}
              </option>
            ))}
          </select>
        </div>
      </div>

      <div className="form-section">
        <label>Image Upload (Optional)</label>
        <input
          type="file"
          accept="image/jpeg,image/png,image/gif,image/webp"
          onChange={handleImageChange}
          disabled={loading}
        />
        <small>Upload an image file (JPG, PNG, GIF, or WebP). Max size: 5MB. Optional - use to analyze visual content for compliance.</small>
        
        {imagePreview && (
          <div className="image-preview">
            <img src={imagePreview} alt="Preview" style={{ maxWidth: '300px', maxHeight: '200px', marginTop: '10px', borderRadius: '4px' }} />
            <p style={{ fontSize: '12px', marginTop: '5px' }}>
              {formData.image_file.name} ({(formData.image_file.size / 1024).toFixed(2)} KB)
            </p>
          </div>
        )}
      </div>

      <button
        type="submit"
        disabled={loading}
        className="submit-button"
      >
        <Send size={18} />
        {loading ? 'Checking...' : 'Check Compliance'}
      </button>

      <div className="form-tips">
        <AlertCircle size={16} />
        <div>
          <strong>Try this non-compliant example:</strong>
          <p>"This miracle cure will guarantee results! FDA-approved weight loss miracle. 100% guaranteed or your money back!"</p>
        </div>
      </div>
    </form>
  );
}

export default AdForm;
