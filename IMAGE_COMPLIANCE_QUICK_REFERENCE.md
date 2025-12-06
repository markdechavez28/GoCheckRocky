# ImageComplianceChecker - Quick Reference

## Installation

```bash
pip install -r backend/requirements.txt
```

## Configuration

Add to `.env`:

```env
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
OPENAI_API_KEY_VISION=sk-proj-xxxxxxxxxxxxx
```

---

## Basic Usage

### 1. Single Image Analysis

```python
from compliance_engine import ImageComplianceChecker, PolicyEngine
from models import ProductCategory

policy_engine = PolicyEngine()
checker = ImageComplianceChecker(policy_engine)

result = checker.analyze_image(
    image_url="https://example.com/image.jpg",
    category=ProductCategory.WEIGHT_LOSS
)

print(f"Score: {result['compliance_score']}/100")
print(f"Violations: {len(result['violations'])}")
```

### 2. Full Ad Compliance (Text + Image)

```python
from compliance_engine import ComplianceGate
from models import AdSubmission, Platform

gate = ComplianceGate()

submission = AdSubmission(
    marketing_copy="Lose weight fast!",
    image_url="https://example.com/before-after.jpg",
    platform=Platform.FACEBOOK,
    product_category=ProductCategory.WEIGHT_LOSS
)

report = gate.check_submission(submission)
print(f"Overall Score: {report.compliance_score}%")
```

### 3. Batch Processing

```python
urls = [
    "https://example.com/weight-loss-1.jpg",
    "https://example.com/weight-loss-2.jpg",
    "https://example.com/hair-loss-1.jpg"
]
categories = [ProductCategory.WEIGHT_LOSS, ProductCategory.WEIGHT_LOSS, ProductCategory.HAIR_LOSS]

results = []
for url, category in zip(urls, categories):
    result = checker.analyze_image(url, category)
    results.append(result)
```

---

## Understanding Results

### Compliance Score

| Score  | Status    | Action                   |
| ------ | --------- | ------------------------ |
| 90-100 | ✅ PASS   | Ready to publish         |
| 70-89  | 🟡 REVIEW | Review before publishing |
| <70    | ❌ FAIL   | Revise before publishing |

### Result Structure

```python
result = {
    'source': 'URL',                          # Original image URL
    'violations': [...],                      # List of violations
    'analysis_summary': 'Summary text',       # Analysis summary
    'compliance_score': 75.5,                 # 0-100 score
    'confidence': 0.85,                       # 0.0-1.0
    'from_cache': False,                      # From cache?
    'details': {
        'analysis_method': 'hybrid',          # 'hybrid' or 'rules_only'
        'has_before_after': True,
        'has_negative_imagery': False,
        'category_issues': ['issue']
    }
}
```

### Violation Object

```python
violation = {
    'id': 'UUID',                             # Unique ID
    'severity': 'CRITICAL|WARNING|INFO',      # Severity
    'category': 'Issue category',             # Category
    'violation_description': 'What\'s wrong',  # Description
    'suggested_fix': 'How to fix it',         # Fix
    'confidence': 0.85                        # Confidence
}
```

---

## Supported Categories

| Category        | Rule Violations                 | Vision Issues               |
| --------------- | ------------------------------- | --------------------------- |
| WEIGHT_LOSS     | Before/after, negative imagery  | Unrealistic transformations |
| HAIR_LOSS       | Before/after, negative imagery  | Fake regrowth claims        |
| MUSCLE_BUILDING | Extreme gains, negative imagery | Photoshopped results        |
| SKIN_CARE       | Before/after, negative imagery  | Unrealistic improvements    |
| ANTI_AGING_MEN  | Before/after, negative imagery  | Exaggerated wrinkles        |
| ED              | Before/after, nudity risk       | Explicit content            |
| PROSTATE_HEALTH | Medical imagery context         | Alarmist visuals            |
| SEXUAL_WELLNESS | Medical imagery, nudity risk    | Explicit content            |
| SPERM_HEALTH    | Medical imagery, nudity risk    | Stigmatizing content        |

---

## Common Violations

### Before/After Comparison (WARNING)

**Issue:** Image has before/after indicators
**Fix:** Add "Results may vary" disclaimer
**Severity:** WARNING (-15 points)

### Negative Body Imagery (CRITICAL)

**Issue:** Demeaning or shame-based body imagery
**Fix:** Use respectful, positive imagery
**Severity:** CRITICAL (-30 points)

### Nudity/Explicit (CRITICAL)

**Issue:** Nude or explicit content
**Fix:** Remove or appropriately obscure
**Severity:** CRITICAL (-30 points)

### Medical Imagery Without Context (WARNING)

**Issue:** Uncontextualized medical equipment/procedures
**Fix:** Add context or disclaimer
**Severity:** WARNING (-15 points)

---

## Caching

### Enable/Disable Cache

```python
# Cache enabled (default)
result = checker.analyze_image(url, category, use_cache=True)

# Cache disabled
result = checker.analyze_image(url, category, use_cache=False)
```

### Check Cache Status

```python
stats = checker.get_cache_stats()
print(f"In-memory: {stats['in_memory_cache_size']} images")
print(f"Persistent: {stats['persistent_cache_entries']} entries")
```

### Clear Cache

```python
# Clear expired entries (30+ days old)
checker.clear_cache(expired_only=True)

# Clear all
checker.clear_cache(expired_only=False)
```

---

## Error Handling

### Check for Errors

```python
result = checker.analyze_image(url, category)

if 'error' in result:
    print(f"Error: {result['error']}")
else:
    print(f"Score: {result['compliance_score']}")
```

### Common Errors

| Error                    | Cause             | Solution           |
| ------------------------ | ----------------- | ------------------ |
| "Failed to fetch image"  | Invalid URL       | Check URL validity |
| "Image too large"        | >20MB             | Compress image     |
| "Timeout fetching image" | Slow server       | Use different URL  |
| "API rate limit"         | Too many requests | Wait and retry     |

---

## Performance Tips

### 1. Use Caching

```python
# Fast on repeat analysis
result = checker.analyze_image(url, category, use_cache=True)
```

### 2. Disable Unnecessary Features

```python
# Rule-based only (faster, no API)
result = checker.analyze_image(url, category, fetch_image=False)
```

### 3. Batch Analysis

```python
# Process multiple images efficiently
for url in urls:
    result = checker.analyze_image(url, category)  # Cached after first
```

---

## Integration Example

```python
from compliance_engine import ComplianceGate
from models import AdSubmission, Platform, ProductCategory
import json

# Create gate
gate = ComplianceGate()

# Create submission
submission = AdSubmission(
    marketing_copy="Transform your body with our proven program!",
    image_url="https://example.com/testimonial.jpg",
    platform=Platform.FACEBOOK,
    product_category=ProductCategory.WEIGHT_LOSS
)

# Run check
report = gate.check_submission(submission)

# Export results
print(json.dumps({
    'submission_id': report.submission_id,
    'score': report.compliance_score,
    'status': report.status,
    'violations': [
        {
            'severity': v.severity.value,
            'category': v.category,
            'description': v.violation_description
        }
        for v in report.violations
    ],
    'recommended_actions': report.recommended_actions
}, indent=2))
```

---

## API Endpoints (if using FastAPI)

### Analyze Image

```http
POST /api/v1/image/analyze
Content-Type: application/json

{
  "image_url": "https://example.com/image.jpg",
  "category": "WEIGHT_LOSS",
  "use_cache": true
}

Response:
{
  "compliance_score": 75.5,
  "status": "REVIEW",
  "violations": [...],
  "analysis_summary": "Image has before/after..."
}
```

### Full Ad Check

```http
POST /api/v1/compliance/check
Content-Type: application/json

{
  "marketing_copy": "Lose weight fast!",
  "image_url": "https://example.com/before-after.jpg",
  "platform": "FACEBOOK",
  "product_category": "WEIGHT_LOSS"
}

Response:
{
  "submission_id": "UUID",
  "score": 65,
  "status": "REVIEW",
  "violations": [...],
  "text_summary": "...",
  "image_analysis": {...},
  "recommended_actions": [...]
}
```

---

## Troubleshooting

### Issue: No violations detected for obvious before/after

**Cause:** Image URL doesn't contain before/after keywords

**Solution:** Use Vision API (requires `OPENAI_API_KEY` set)

### Issue: Vision API returns error

**Cause:** Missing API key or rate limit exceeded

**Solution:** Check `.env` has valid `OPENAI_API_KEY`

### Issue: Analysis takes >5 seconds

**Cause:** Vision API call or image download

**Solution:** Use `fetch_image=False` to skip download

### Issue: Cache growing too large

**Cause:** Too many unique images analyzed

**Solution:** Call `clear_cache(expired_only=True)` regularly

---

## Files

| File                                 | Purpose             |
| ------------------------------------ | ------------------- |
| `compliance_engine.py`               | Main implementation |
| `models.py`                          | Data models         |
| `.env`                               | Configuration       |
| `IMAGE_COMPLIANCE_CHECKER.md`        | Full documentation  |
| `IMAGE_COMPLIANCE_EXAMPLES.py`       | Usage examples      |
| `IMAGE_COMPLIANCE_TECHNICAL_SPEC.md` | Technical details   |

---

## Support

**Documentation:** See `IMAGE_COMPLIANCE_CHECKER.md`
**Examples:** See `IMAGE_COMPLIANCE_EXAMPLES.py`
**Technical Spec:** See `IMAGE_COMPLIANCE_TECHNICAL_SPEC.md`
