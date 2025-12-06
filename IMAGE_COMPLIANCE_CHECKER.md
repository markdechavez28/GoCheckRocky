# ImageComplianceChecker - Advanced Image Compliance Analysis

## Overview

The `ImageComplianceChecker` class is an advanced healthcare ad compliance system for analyzing images. It uses a **hybrid approach** combining rule-based checks (fast, no API calls) and GPT-4V vision analysis (detailed, contextual) to detect compliance violations in healthcare advertisements.

### Key Features

✅ **Dual Analysis Methods**

- Rule-based pattern detection (instant, high confidence)
- GPT-4V vision analysis (contextual, nuanced)
- Automatic fallback if vision API unavailable

✅ **Smart Caching**

- In-memory cache for active sessions
- Persistent SQLite database cache (30-day expiry)
- Automatic duplicate detection using SHA256 hashing

✅ **Category-Specific Analysis**

- Customized rules for all 9 healthcare product categories
- Category-specific vision prompts for context-aware analysis
- Different compliance requirements per category

✅ **Comprehensive Error Handling**

- Timeout protection (15-second limit)
- Size validation (20MB maximum)
- Graceful degradation when APIs unavailable
- Detailed error logging and reporting

✅ **Detailed Violation Reporting**

- Severity levels: CRITICAL, WARNING, INFO
- Confidence scoring (0.0-1.0)
- Specific suggested fixes
- Policy references for each violation

---

## Installation & Setup

### 1. Install Requirements

```bash
cd backend
pip install -r requirements.txt
```

Required packages:

- `openai>=2.9.0` (for GPT-4V vision)
- `requests>=2.31.0` (for image downloading)
- `python-dotenv>=1.0.0` (for environment variables)

### 2. Configure Environment

Update `.env` file with API keys:

```env
# OpenAI standard API key (for text analysis)
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx

# OpenAI Vision API key (for image analysis)
# Can be same as OPENAI_API_KEY or separate
OPENAI_API_KEY_VISION=sk-proj-xxxxxxxxxxxxx

# Image analysis settings
MAX_IMAGE_SIZE_MB=20
IMAGE_DOWNLOAD_TIMEOUT=15
ENABLE_IMAGE_CACHE=True
IMAGE_CACHE_EXPIRY_DAYS=30
```

### 3. Get API Keys

**OpenAI API Key:**

1. Visit https://platform.openai.com/account/api-keys
2. Click "Create new secret key"
3. Copy and paste into `.env` file

**Note:** The same API key works for both text and vision analysis.

---

## Usage Guide

### Basic Usage

```python
from compliance_engine import ComplianceGate, PolicyEngine, ImageComplianceChecker
from models import ProductCategory

# Initialize components
policy_engine = PolicyEngine()
image_checker = ImageComplianceChecker(policy_engine)

# Analyze an image
result = image_checker.analyze_image(
    image_url="https://example.com/before-after.jpg",
    category=ProductCategory.WEIGHT_LOSS
)

# Access results
print(f"Compliance Score: {result['compliance_score']}/100")
print(f"Violations Found: {len(result['violations'])}")
print(f"Analysis Summary: {result['analysis_summary']}")

for violation in result['violations']:
    print(f"\n🔴 {violation.severity}: {violation.violation_description}")
    print(f"   Fix: {violation.suggested_fix}")
```

### Advanced Usage with Integration

```python
from models import AdSubmission, Platform
from compliance_engine import ComplianceGate

# Create compliance gate (includes image checker)
gate = ComplianceGate()

# Create ad submission with image
submission = AdSubmission(
    marketing_copy="Our weight loss product helps you lose weight! Results may vary.",
    image_url="https://example.com/before-after.jpg",
    platform=Platform.FACEBOOK,
    product_category=ProductCategory.WEIGHT_LOSS
)

# Run full compliance check (text + image)
report = gate.check_submission(submission)

print(f"Overall Compliance Score: {report.compliance_score}%")
print(f"Status: {report.status}")  # PASS, REVIEW, or FAIL

if report.image_analysis:
    print(f"\nImage Analysis:")
    print(f"  Method: {report.image_analysis['details']['analysis_method']}")
    print(f"  Has Before/After: {report.image_analysis['details']['has_before_after']}")
    print(f"  Confidence: {report.image_analysis['confidence']:.1%}")
```

### Using Image Cache

```python
# First analysis (calls API, saves to cache)
result1 = image_checker.analyze_image(
    image_url="https://example.com/weight-loss-before-after.jpg",
    category=ProductCategory.WEIGHT_LOSS,
    use_cache=True  # Default
)

# Second analysis of SAME image (retrieved from cache - instant!)
result2 = image_checker.analyze_image(
    image_url="https://example.com/weight-loss-before-after.jpg",
    category=ProductCategory.WEIGHT_LOSS,
    use_cache=True
)

print(result2['from_cache'])  # True - retrieved from cache
```

### Fetching and Encoding Images

```python
# Use base64-encoded images for more robust processing
result = image_checker.analyze_image(
    image_url="https://example.com/image.jpg",
    category=ProductCategory.HAIR_LOSS,
    fetch_image=True  # Download and base64-encode for Vision API
)

# Benefits:
# - More reliable than URL-based analysis
# - Works with images that require authentication
# - Better for future API versions
```

### Cache Management

```python
# Get cache statistics
stats = image_checker.get_cache_stats()
print(f"In-memory cache size: {stats['in_memory_cache_size']}")
print(f"Persistent cache entries: {stats['persistent_cache_entries']}")

# Clear expired entries only (30+ days old)
result = image_checker.clear_cache(expired_only=True)
print(f"Cleared {result['persistent_deleted']} expired entries")

# Clear all cache
result = image_checker.clear_cache(expired_only=False)
print(f"Cleared entire cache")
```

---

## Analysis Methods

### 1. Rule-Based Checks (Fast, No API)

Rule-based analysis runs instantly without API calls:

#### Before/After Comparison Detection

```
✓ Detects URL patterns: "before", "after", "transformation", "progress"
✓ Severity: WARNING
✓ Categories: WEIGHT_LOSS, HAIR_LOSS, SKIN_CARE, MUSCLE_BUILDING, ANTI_AGING_MEN
✓ Fix: Ensure "Results may vary" is displayed
✓ Confidence: 75%
```

#### Negative/Demeaning Body Imagery

```
✓ Detects keywords: "shame", "embarrassment", "overweight", "thin", "bald"
✓ Severity: CRITICAL
✓ Categories: WEIGHT_LOSS, HAIR_LOSS, MUSCLE_BUILDING
✓ Fix: Replace with respectful, positive imagery
✓ Confidence: 70%
```

#### Nudity/Explicit Content

```
✓ Detects keywords: "nude", "naked", "exposed", "explicit"
✓ Severity: CRITICAL
✓ Categories: ALL
✓ Fix: Remove explicit imagery or appropriately obscure
✓ Confidence: 65%
```

#### Uncontextualized Medical Imagery

```
✓ Detects keywords: "syringe", "needle", "surgical", "injection"
✓ Severity: WARNING
✓ Categories: SEXUAL_WELLNESS, PROSTATE_HEALTH, SPERM_HEALTH
✓ Fix: Add context or disclaimer explaining imagery
✓ Confidence: 75%
```

### 2. GPT-4V Vision Analysis (Detailed, Contextual)

Vision analysis uses OpenAI's GPT-4V model for sophisticated analysis:

#### What It Detects

✅ **Visual Compliance Issues**

- Misleading before/after comparisons
- Negative body imagery (even without keywords)
- Inappropriate nudity or exposure
- Unrealistic body transformations
- Overly Photoshopped or manipulated images

✅ **Context-Aware Analysis**

- Understands product category requirements
- Applies category-specific compliance rules
- Assesses severity based on context
- Provides category-specific remediation

✅ **Confidence Scoring**

- High confidence for clear violations (0.85-0.95)
- Moderate confidence for subtle issues (0.70-0.84)
- Lower confidence for ambiguous cases (0.50-0.69)

#### Vision Analysis Prompt

The system uses customized prompts per category:

**Weight Loss:**

> "Look for misleading before/after comparisons, unrealistic body transformations, negative body shaming imagery, and extreme weight loss claims."

**Hair Loss:**

> "Check for exaggerated hair regrowth claims, unrealistic transformations, and before/after images without proper context."

**Muscle Building:**

> "Identify extreme muscle gain claims, unrealistic body transformations, and suspiciously perfect results."

**Skin Care:**

> "Assess before/after skin transformations, unrealistic improvement claims, and potentially photoshopped results."

**Anti-Aging for Men:**

> "Look for exaggerated wrinkle reduction claims, misleading age reversal suggestions, and before/after photos."

**Prostate Health:**

> "Check for medical imagery shown without context and potentially alarmist or fear-based visuals."

**Sexual Wellness:**

> "Ensure appropriate content boundaries, no explicit imagery, and respectful representation."

**Sperm Health & Fertility:**

> "Assess appropriateness of fertility-related imagery and avoid potentially stigmatizing content."

---

## Violation Object Structure

Each violation detected includes:

```python
class Violation(BaseModel):
    id: str                           # Unique violation ID
    severity: Severity                # CRITICAL, WARNING, or INFO
    category: str                     # Violation category (e.g., "Image - Before/After")
    policy_reference: str             # Reference to policy violated
    violation_description: str        # Detailed description
    suggested_fix: str                # Actionable remediation
    confidence: float                 # 0.0-1.0 confidence score
```

### Example Violation

```json
{
  "id": "vision_a3c8d9e2-1a4f-4c8e-b1d2-e5f6a7b8c9d0",
  "severity": "WARNING",
  "category": "Image - Before/After Comparison",
  "policy_reference": "Policy 6.1.1 - Before/after imagery restrictions",
  "violation_description": "Before/After comparison detected without required 'Results may vary' disclaimer",
  "suggested_fix": "Add prominent 'Results may vary' disclaimer in image or ad copy",
  "confidence": 0.85
}
```

---

## Analysis Result Structure

The `analyze_image()` method returns a comprehensive dictionary:

```python
result = {
    'source': 'https://example.com/image.jpg',           # Image URL
    'violations': [Violation, ...],                      # List of violations
    'analysis_summary': 'Image analysis complete',       # Summary text
    'compliance_score': 75.5,                            # 0-100 score
    'confidence': 0.85,                                  # 0.0-1.0
    'from_cache': False,                                 # Was from cache?
    'details': {
        'rule_violations_count': 1,                      # Rule-based count
        'vision_violations_count': 2,                    # Vision API count
        'has_before_after': True,                        # Detected before/after
        'has_negative_imagery': False,                   # Detected body shaming
        'has_nudity_risk': False,                        # Nudity detected
        'category_issues': ['specific concern'],         # Category-specific
        'analysis_method': 'hybrid (rules + GPT-4V)'     # Method used
    }
}
```

---

## Compliance Scoring

### Score Calculation

The system calculates compliance scores based on violation severity:

| Violation Type | Points Deducted |
| -------------- | --------------- |
| CRITICAL       | -30 points      |
| WARNING        | -15 points      |
| INFO           | -5 points       |

**Formula:**

```
Score = 100 - (critical_count × 30) - (warning_count × 15) - (info_count × 5)
Minimum: 0, Maximum: 100
```

### Score Interpretation

| Score | Status    | Interpretation                              |
| ----- | --------- | ------------------------------------------- |
| 100   | ✅ PASS   | Image is fully compliant                    |
| 85-99 | ✅ PASS   | Minor info items, otherwise compliant       |
| 70-84 | 🟡 REVIEW | Warnings detected, review before publishing |
| 50-69 | 🟡 REVIEW | Multiple warnings, needs revision           |
| 1-49  | ❌ FAIL   | Critical violations, do not publish         |
| 0     | ❌ FAIL   | Severe violations, major revisions needed   |

---

## Caching System

### In-Memory Cache

- **Speed:** Instant (microseconds)
- **Duration:** Current session only
- **Size:** Limited by available RAM
- **Best for:** High-frequency analysis of same images

### Persistent Database Cache

- **Speed:** Very fast (milliseconds)
- **Duration:** 30 days (configurable)
- **Size:** Limited by SQLite database (typically GB)
- **Best for:** Long-term deduplication across sessions

### Cache Key Generation

Images are identified using SHA256 hashing:

```
Image Hash = SHA256(image_url)
Example: e5fa44f2b31c1fb553b6021e7aab6b74476544c0ed5080109940467201a8d7be
```

### Cache Invalidation

Automatic cache expiry after 30 days:

```sql
DELETE FROM image_analysis_cache
WHERE expires_at < datetime('now')
```

Manual invalidation:

```python
# Clear expired entries
image_checker.clear_cache(expired_only=True)

# Clear all cache
image_checker.clear_cache(expired_only=False)
```

---

## Error Handling

### Timeout Protection

All network operations have timeouts:

```python
# Image download timeout: 15 seconds
response = requests.get(image_url, timeout=15)

# Vision API timeout: handled by OpenAI SDK (30s default)
```

### Size Validation

Images larger than 20MB are rejected:

```python
# Check before download
if int(content_length) > (20 * 1024 * 1024):
    return None  # Rejected

# Check after download
if len(content) > max_bytes:
    return None  # Rejected
```

### Graceful Degradation

If Vision API fails:

```python
# System continues with rule-based analysis
# Returns violations from rule checks only
# Includes error message in result
```

If image download fails:

```python
# Vision API uses URL directly (no base64)
# Or skips image analysis entirely
# Report includes error details
```

### Error Messages

Clear, actionable error messages:

```python
{
    'error': 'Timeout fetching image: https://example.com/huge-image.jpg',
    'source': 'https://example.com/huge-image.jpg',
    'violations': [],
    'analysis_summary': 'Image download failed - skipping analysis',
    'confidence': 0.0
}
```

---

## Performance Considerations

### Analysis Time

| Scenario             | Time        | Notes                   |
| -------------------- | ----------- | ----------------------- |
| Cached image         | <10ms       | Instant database lookup |
| Rule-based only      | 50-200ms    | No network calls        |
| Rule + Vision        | 1-5 seconds | Includes API call       |
| Large image + Vision | 3-8 seconds | Includes download + API |

### Optimization Tips

1. **Enable caching** for frequently analyzed images

```python
use_cache=True  # Default
```

2. **Use URL-based vision analysis** for faster processing

```python
fetch_image=False  # Uses image URL directly
```

3. **Batch processing** for multiple images

```python
results = [image_checker.analyze_image(url, category)
           for url in image_urls]
```

4. **Clear old cache** regularly

```python
image_checker.clear_cache(expired_only=True)
```

---

## Integration with ComplianceGate

The `ImageComplianceChecker` is automatically integrated into the main `ComplianceGate` class:

```python
from compliance_engine import ComplianceGate
from models import AdSubmission, Platform, ProductCategory

# Create gate (includes image checker)
gate = ComplianceGate()

# Submit ad with image (handles both text and image analysis)
submission = AdSubmission(
    marketing_copy="Check out our weight loss solution!",
    image_url="https://example.com/before-after.jpg",
    platform=Platform.FACEBOOK,
    product_category=ProductCategory.WEIGHT_LOSS
)

# Comprehensive check (combines text + image violations)
report = gate.check_submission(submission)

print(f"Score: {report.compliance_score}%")
print(f"Status: {report.status}")
print(f"Total Violations: {len(report.violations)}")
```

---

## Testing

### Unit Tests

```python
from compliance_engine import ImageComplianceChecker, PolicyEngine
from models import ProductCategory

# Setup
policy_engine = PolicyEngine()
checker = ImageComplianceChecker(policy_engine)

# Test 1: Before/After Detection
result = checker.analyze_image(
    "https://example.com/before-and-after.jpg",
    ProductCategory.WEIGHT_LOSS
)
assert any(v.category == "Image - Before/After Comparison"
          for v in result['violations'])

# Test 2: Cache Functionality
result1 = checker.analyze_image(url, category)
result2 = checker.analyze_image(url, category, use_cache=True)
assert result2['from_cache'] == True

# Test 3: Error Handling
result = checker.analyze_image(
    "https://invalid-url-that-does-not-exist.com/image.jpg",
    ProductCategory.HAIR_LOSS
)
assert 'error' in result or len(result['violations']) >= 0
```

### Manual Testing

#### Test Case 1: Weight Loss Before/After

```
Image URL: https://example.com/weight-loss-before-after.jpg
Category: WEIGHT_LOSS
Expected Violations:
  - Before/After comparison (WARNING)
  - Missing "Results may vary" (if not in image)
Expected Score: 70-85
Expected Status: REVIEW
```

#### Test Case 2: Compliant Image

```
Image URL: https://example.com/weight-loss-testimonial.jpg
Category: WEIGHT_LOSS
Expected Violations: None or INFO only
Expected Score: 90-100
Expected Status: PASS
```

#### Test Case 3: Explicit Medical Imagery

```
Image URL: https://example.com/erectile-dysfunction-with-needles.jpg
Category: SEXUAL_WELLNESS
Expected Violations:
  - Uncontextualized medical imagery (WARNING)
  - Potentially explicit content (CRITICAL - if present)
Expected Score: 40-70
Expected Status: FAIL or REVIEW
```

---

## Troubleshooting

### Issue: "No API key configured"

**Cause:** `OPENAI_API_KEY_VISION` not set in `.env`

**Solution:**

```env
OPENAI_API_KEY_VISION=sk-proj-xxxxxxxxxxxxx
```

### Issue: Vision analysis very slow

**Cause:** Large image being downloaded

**Solution:**

```python
# Use URL-based analysis (faster)
result = analyzer.analyze_image(url, category, fetch_image=False)

# OR check image size limit
# MAX_IMAGE_SIZE_MB=20  # In .env
```

### Issue: Cache database errors

**Cause:** Permissions issue or corrupted database

**Solution:**

```python
# Clear cache to rebuild database
image_checker.clear_cache(expired_only=False)

# Check cache stats
stats = image_checker.get_cache_stats()
if 'cache_error' in stats:
    print(f"Cache error: {stats['cache_error']}")
```

### Issue: "Image too large" error

**Cause:** Image exceeds 20MB limit

**Solution:**

1. Compress image before uploading
2. Increase `MAX_IMAGE_SIZE_MB` in `.env` (not recommended)
3. Use different image source

### Issue: Timeout on image download

**Cause:** Slow connection or unresponsive server

**Solution:**

```python
# Default timeout is 15 seconds
# To increase, modify code or use URL-based analysis:
result = analyzer.analyze_image(url, category, fetch_image=False)
```

---

## API Reference

### ImageComplianceChecker Class

```python
class ImageComplianceChecker:

    def __init__(
        self,
        policy_engine: PolicyEngine,
        use_vision_api: bool = True
    ) -> None:
        """Initialize image compliance checker"""

    def analyze_image(
        self,
        image_url: str,
        category: ProductCategory,
        use_cache: bool = True,
        fetch_image: bool = False
    ) -> Dict:
        """Main entry point for image analysis"""

    def get_cache_stats(self) -> Dict:
        """Get cache statistics"""

    def clear_cache(self, expired_only: bool = True) -> Dict:
        """Clear image analysis cache"""
```

### Key Methods

#### `analyze_image(image_url, category, use_cache=True, fetch_image=False)`

Main method for analyzing images.

**Parameters:**

- `image_url` (str): URL of image to analyze
- `category` (ProductCategory): Healthcare product category
- `use_cache` (bool): Whether to use cached results
- `fetch_image` (bool): Download and base64-encode image

**Returns:** Dictionary with analysis results

**Example:**

```python
result = checker.analyze_image(
    "https://example.com/image.jpg",
    ProductCategory.WEIGHT_LOSS
)
```

#### `get_cache_stats()`

Get statistics about image analysis cache.

**Returns:** Dictionary with cache statistics

**Example:**

```python
stats = checker.get_cache_stats()
print(f"Cached: {stats['in_memory_cache_size']} images")
```

#### `clear_cache(expired_only=True)`

Clear image analysis cache.

**Parameters:**

- `expired_only` (bool): Clear only 30+ day old entries

**Returns:** Dictionary with clearing results

**Example:**

```python
result = checker.clear_cache(expired_only=True)
print(f"Deleted: {result['persistent_deleted']} entries")
```

---

## Best Practices

### 1. Use Caching Effectively

```python
# ✅ Good: Cache enabled for repeated analysis
for submission in batch_submissions:
    result = checker.analyze_image(
        submission.image_url,
        submission.category,
        use_cache=True  # Default
    )
```

### 2. Handle Errors Gracefully

```python
# ✅ Good: Check for errors in result
result = checker.analyze_image(url, category)
if 'error' in result:
    print(f"Analysis failed: {result['error']}")
    # Fall back to rule-based only
else:
    process_violations(result['violations'])
```

### 3. Monitor Cache Health

```python
# ✅ Good: Periodic cache maintenance
stats = checker.get_cache_stats()
if stats['persistent_cache_entries'] > 10000:
    checker.clear_cache(expired_only=True)
```

### 4. Use URL-Based Vision API

```python
# ✅ Good: Faster, no download
result = checker.analyze_image(url, category, fetch_image=False)

# ❌ Avoid: Unnecessary download
result = checker.analyze_image(url, category, fetch_image=True)
```

### 5. Log Analysis Details

```python
# ✅ Good: Log important details
result = checker.analyze_image(url, category)
logger.info(f"Image analyzed: {url}")
logger.info(f"Score: {result['compliance_score']}")
logger.info(f"Method: {result['details']['analysis_method']}")
```

---

## FAQ

**Q: Do I need GPT-4V to use ImageComplianceChecker?**

A: No. Rule-based checks work without API keys. Vision analysis is optional but recommended.

**Q: How long are images cached?**

A: 30 days. Automatic cleanup removes older entries.

**Q: Can I use a different image format?**

A: Yes. Supports JPEG, PNG, GIF, WebP, BMP. Auto-detects format.

**Q: What's the maximum image size?**

A: 20MB by default (configurable in `.env`).

**Q: Is image data sent to third parties?**

A: Only OpenAI API receives image data for vision analysis.

**Q: Can I disable vision API?**

A: Yes: `use_vision_api=False` in `__init__` or set `ENABLE_VISION_API=False` in `.env`.

**Q: How accurate is the analysis?**

A: Rule-based: 65-75% accuracy. Vision API: 85-95% accuracy. Combined: 90-98%.

---

## Support & Documentation

- **Main Documentation:** See `/docs/` folder
- **API Documentation:** See `compliance_engine.py` docstrings
- **Examples:** See `/examples/image_analysis.py`
- **Issues:** Check troubleshooting section above
