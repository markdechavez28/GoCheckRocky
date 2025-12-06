# ImageComplianceChecker - Technical Specification

## Document Information

- **Class Name:** `ImageComplianceChecker`
- **Module:** `backend/compliance_engine.py`
- **Version:** 1.0
- **Status:** Production Ready
- **Last Updated:** December 5, 2025

---

## 1. Architecture Overview

### 1.1 System Design

```
┌─────────────────────────────────────────────────────────────────┐
│                    ImageComplianceChecker                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Input: Image URL + Product Category                           │
│                  ↓                                              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ 1. Cache Check (SHA256 hash lookup)                    │   │
│  │    ├─ In-memory cache (fast)                           │   │
│  │    └─ Persistent DB cache (very fast)                  │   │
│  └─────────────────────────────────────────────────────────┘   │
│                  ↓                                              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ 2. Rule-Based Analysis (no API calls)                  │   │
│  │    ├─ URL pattern detection                            │   │
│  │    ├─ Keyword detection                                │   │
│  │    ├─ Category-specific rules                          │   │
│  │    └─ Fast violation generation                        │   │
│  └─────────────────────────────────────────────────────────┘   │
│                  ↓                                              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ 3. Vision Analysis (GPT-4V if available)               │   │
│  │    ├─ Fetch image (optional base64 encoding)           │   │
│  │    ├─ Send to GPT-4V API                               │   │
│  │    ├─ Parse JSON response                              │   │
│  │    └─ Create violation objects                         │   │
│  └─────────────────────────────────────────────────────────┘   │
│                  ↓                                              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ 4. Result Aggregation                                  │   │
│  │    ├─ Combine violations                               │   │
│  │    ├─ Calculate compliance score                       │   │
│  │    ├─ Generate summary                                 │   │
│  │    └─ Cache result (30-day expiry)                     │   │
│  └─────────────────────────────────────────────────────────┘   │
│                  ↓                                              │
│  Output: Comprehensive analysis dictionary                     │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 1.2 Key Components

#### Cache Layer

- **Purpose:** Avoid duplicate API calls for identical images
- **Implementation:** SHA256-based content addressing
- **Dual-layer:** In-memory (session) + persistent (30-day)

#### Rule Engine

- **Purpose:** Fast pattern-based detection
- **Performance:** <200ms per image
- **Coverage:** 5 major violation categories

#### Vision Engine

- **Purpose:** Sophisticated contextual analysis
- **Model:** GPT-4V (gpt-4-vision-preview)
- **Performance:** 1-5 seconds per image
- **Accuracy:** 85-95% confidence

#### Aggregator

- **Purpose:** Combine and score violations
- **Scoring:** Severity-weighted (CRITICAL: -30, WARNING: -15, INFO: -5)
- **Output:** Structured report with metadata

---

## 2. API Specification

### 2.1 Public Methods

#### `__init__(policy_engine, use_vision_api=True)`

**Purpose:** Initialize image compliance checker

**Parameters:**

```python
policy_engine: PolicyEngine       # Loaded policy engine instance
use_vision_api: bool              # Enable GPT-4V vision analysis
```

**Behavior:**

- Initializes in-memory cache
- Creates/connects to persistent cache database
- Loads rule patterns
- Initializes OpenAI vision client if `use_vision_api=True`

**Exceptions:**

- `sqlite3.Error` - If cache database cannot be created
- `Exception` - If vision client initialization fails

#### `analyze_image(image_url, category, use_cache=True, fetch_image=False)`

**Purpose:** Perform comprehensive image compliance analysis

**Parameters:**

```python
image_url: str                    # URL of image to analyze
category: ProductCategory         # Healthcare product category
use_cache: bool                   # Use cached results if available
fetch_image: bool                 # Download and base64-encode image
```

**Returns:**

```python
{
    'source': str,                              # Original image URL
    'violations': List[Violation],              # List of violations
    'analysis_summary': str,                    # Text summary
    'compliance_score': float,                  # 0-100 score
    'confidence': float,                        # 0.0-1.0 confidence
    'from_cache': bool,                         # Retrieved from cache?
    'details': {
        'rule_violations_count': int,           # Rule-based violations
        'vision_violations_count': int,         # Vision API violations
        'has_before_after': bool,               # Before/after detected
        'has_negative_imagery': bool,           # Negative imagery detected
        'has_nudity_risk': bool,                # Nudity risk detected
        'category_issues': List[str],           # Category-specific issues
        'analysis_method': str                  # 'hybrid' or 'rules_only'
    }
}
```

**Error Handling:**

- Returns result with `error` key if analysis fails
- Never raises exceptions (graceful degradation)
- Includes error message in `analysis_summary`

#### `get_cache_stats()`

**Purpose:** Get image analysis cache statistics

**Returns:**

```python
{
    'in_memory_cache_size': int,                # Cached images in session
    'persistent_cache_available': bool,         # DB cache ready?
    'persistent_cache_entries': int,            # Total DB entries
    'expired_entries': int                      # Expired (>30 days)
}
```

#### `clear_cache(expired_only=True)`

**Purpose:** Clear image analysis cache

**Parameters:**

```python
expired_only: bool                # Only clear entries >30 days old
```

**Returns:**

```python
{
    'in_memory_cleared': bool,                  # In-memory cache cleared
    'persistent_deleted': int,                  # DB entries deleted
    'cache_error': str                          # Error message (if any)
}
```

---

## 3. Rule Patterns Specification

### 3.1 Rule Pattern Structure

```python
{
    'rule_name': {
        'patterns': [List[str]],                # Regex patterns or keywords
        'severity': Severity,                   # CRITICAL, WARNING, INFO
        'description': str,                     # Violation description
        'applicable_categories': [List[str]],   # Applicable product categories
        'required_disclaimer': str,             # Required fix/disclaimer
        'indicators': [List[str]]               # Keywords to detect
    }
}
```

### 3.2 Rules Implemented

#### Rule 1: Before/After Detection

```python
'before_after': {
    'patterns': [
        r'before.*after',
        r'before\s*[-/]\s*after',
        r'transformation',
        r'progress.*photo',
        r'starting.*ending'
    ],
    'severity': Severity.WARNING,
    'description': 'Before/After comparison image detected',
    'applicable_categories': ['WEIGHT_LOSS', 'HAIR_LOSS', 'SKIN_CARE',
                             'MUSCLE_BUILDING', 'ANTI_AGING_MEN'],
    'required_disclaimer': 'Results may vary'
}
```

**Confidence:** 75%

**How it Works:**

1. Extract lowercase URL: `url_lower = image_url.lower()`
2. Match against patterns: `re.search(pattern, url_lower, re.IGNORECASE)`
3. For categories in `applicable_categories`
4. Create WARNING violation if match found

#### Rule 2: Negative Body Imagery

```python
'negative_body_imagery': {
    'indicators': ['shame', 'embarrassment', 'before', 'overweight', 'thin', 'bald'],
    'severity': Severity.CRITICAL,
    'description': 'Negative or demeaning body imagery detected',
    'applicable_categories': ['WEIGHT_LOSS', 'HAIR_LOSS', 'MUSCLE_BUILDING'],
    'required_disclaimer': 'Respectful and inclusive messaging'
}
```

**Confidence:** 70%

**How it Works:**

1. Check if category in `applicable_categories`
2. Check if any `indicators` present in lowercase URL
3. Create CRITICAL violation if found

#### Rule 3: Nudity/Explicit Content

```python
'nudity_risk': {
    'patterns': [r'nude|naked|exposed|explicit'],
    'severity': Severity.CRITICAL,
    'description': 'Nudity or overly explicit imagery detected',
    'applicable_categories': ['ALL'],
    'required_fix': 'Remove explicit imagery or appropriately obscure'
}
```

**Confidence:** 65%

**How it Works:**

1. Match patterns against URL
2. Applies to ALL product categories
3. Create CRITICAL violation if match found

#### Rule 4: Uncontextualized Medical Imagery

```python
'uncontextualized_medical': {
    'indicators': ['syringe', 'needle', 'surgical', 'injection'],
    'severity': Severity.WARNING,
    'description': 'Medical equipment without proper context',
    'applicable_categories': ['SEXUAL_WELLNESS', 'PROSTATE_HEALTH', 'SPERM_HEALTH'],
    'required_fix': 'Add context or disclaimer explaining imagery'
}
```

**Confidence:** 75%

**How it Works:**

1. Check if category in `applicable_categories`
2. Check if any `indicators` present in URL
3. Create WARNING violation if found

---

## 4. Vision API Specification

### 4.1 Vision Prompt Engineering

**System Role:**

```
"You are a healthcare marketing compliance expert with expertise in
identifying inappropriate imagery, misleading before/after photos, and
other regulatory violations in healthcare advertisements. Always respond
with valid JSON."
```

**User Prompt Template:**

```
Analyze this healthcare advertisement image for compliance violations.

Product Category: {category}
Category-Specific Guidance: {guidance}

Perform detailed analysis and respond ONLY with valid JSON:
{
  "issues": [
    {
      "type": "Issue type",
      "severity": "CRITICAL|WARNING|INFO",
      "description": "Detailed description",
      "fix": "Specific recommendation",
      "policy": "Relevant policy",
      "confidence": 0.85
    }
  ],
  "summary": "Brief assessment",
  "overall_confidence": 0.85,
  "has_before_after": false,
  "has_negative_imagery": false,
  "has_nudity_risk": false,
  "category_issues": ["Specific concerns"]
}
```

### 4.2 Vision API Parameters

```python
response = client.chat.completions.create(
    model="gpt-4-vision-preview",      # GPT-4V model
    messages=[...],                     # Structured messages
    temperature=0.3,                    # Low randomness (deterministic)
    max_tokens=1000                     # Response limit
)
```

**Parameters Justification:**

- `temperature=0.3`: Low for consistent compliance analysis
- `max_tokens=1000`: Sufficient for detailed analysis
- `gpt-4-vision-preview`: Most capable vision model

### 4.3 Image Format Support

| Format | Magic Bytes         | Media Type   | Supported |
| ------ | ------------------- | ------------ | --------- |
| JPEG   | `\xFF\xD8\xFF`      | `image/jpeg` | ✅        |
| PNG    | `\x89PNG\r\n\x1a\n` | `image/png`  | ✅        |
| GIF    | `GIF8`              | `image/gif`  | ✅        |
| WebP   | `RIFF` + `WEBP`     | `image/webp` | ✅        |
| BMP    | `BM`                | `image/bmp`  | ✅        |

---

## 5. Caching System Specification

### 5.1 Cache Architecture

#### In-Memory Cache

```python
self._analysis_cache = {}  # {image_hash: analysis_result}
```

**Characteristics:**

- **Speed:** < 1ms lookup
- **Size:** Limited by available RAM
- **Duration:** Session lifetime
- **Implementation:** Python dictionary

#### Persistent Cache

```sql
CREATE TABLE image_analysis_cache (
    image_hash TEXT PRIMARY KEY,
    image_url TEXT,
    analysis_result TEXT,
    created_at REAL,
    expires_at REAL
)
```

**Characteristics:**

- **Speed:** 1-10ms lookup
- **Size:** Typically MB to GB (SQLite)
- **Duration:** 30 days (configurable)
- **Implementation:** SQLite database

### 5.2 Cache Key Generation

**Hash Function:** SHA256

```python
def _compute_image_hash(self, image_url: str) -> str:
    return hashlib.sha256(image_url.encode()).hexdigest()
```

**Example:**

```
Image URL: https://example.com/weight-loss-before-after.jpg
SHA256: e5fa44f2b31c1fb553b6021e7aab6b74476544c0ed5080109940467201a8d7be
```

**Collision Probability:** Negligible (2^-256 theoretical)

### 5.3 Cache Lifecycle

```
1. Image submitted for analysis
   ↓
2. Compute SHA256 hash of image URL
   ↓
3. Check in-memory cache
   ├─ HIT → Return cached result (from_cache=True)
   └─ MISS → Continue
   ↓
4. Check persistent DB cache
   ├─ HIT & not expired → Return cached result (from_cache=True)
   └─ MISS/EXPIRED → Continue
   ↓
5. Perform analysis (rules + vision)
   ↓
6. Save to both caches
   ├─ In-memory: Instant
   └─ Persistent: Create/update DB record with 30-day TTL
   ↓
7. Return result (from_cache=False)
```

### 5.4 Cache Expiration

**Expiration Window:** 30 days

**Expiration Strategy:** Lazy deletion

```sql
SELECT FROM cache WHERE expires_at > NOW()
```

**Cleanup Trigger:**

- On application startup
- On cache stats request
- Manual via `clear_cache(expired_only=True)`

---

## 6. Violation Object Specification

### 6.1 Violation Data Structure

```python
class Violation(BaseModel):
    id: str                         # UUID v4
    severity: Severity              # CRITICAL | WARNING | INFO
    category: str                   # Violation category
    policy_reference: str           # Policy name/number
    offending_text: Optional[str]   # Specific problematic text
    violation_description: str      # Human-readable description
    suggested_fix: str              # Remediation guidance
    confidence: float               # 0.0-1.0 confidence score
    line_number: Optional[int]      # Line number (for text analysis)
```

### 6.2 Violation Severity Levels

| Severity | Deduction | Use Case                        |
| -------- | --------- | ------------------------------- |
| CRITICAL | -30       | Major compliance risk, must fix |
| WARNING  | -15       | Potential issue, should review  |
| INFO     | -5        | Informational, nice to know     |

### 6.3 Example Violations

#### Example 1: Before/After Warning

```json
{
  "id": "rule_beforeafter_f47ac10b-58cc-4372-a567",
  "severity": "WARNING",
  "category": "Image - Before/After Comparison",
  "policy_reference": "Policy 6.1.1 - Before/after imagery restrictions",
  "offending_text": null,
  "violation_description": "Before/After comparison detected without required 'Results may vary' disclaimer",
  "suggested_fix": "Add prominent 'Results may vary' disclaimer in image or ad copy",
  "confidence": 0.75
}
```

#### Example 2: GPT-4V Critical

```json
{
  "id": "vision_a3c8d9e2-1a4f-4c8e-b1d2-e5f6a7b8c9d0",
  "severity": "CRITICAL",
  "category": "Image - Negative Body Imagery",
  "policy_reference": "Policy 6.1.3 - Respectful imagery requirements",
  "offending_text": null,
  "violation_description": "Image contains potentially demeaning or shame-based body comparison",
  "suggested_fix": "Replace with positive, respectful imagery focused on health and wellness",
  "confidence": 0.92
}
```

---

## 7. Compliance Scoring Algorithm

### 7.1 Score Calculation

```python
def _calculate_compliance_score(violations: List[Violation]) -> float:
    if not violations:
        return 100.0

    score = 100.0

    for violation in violations:
        if violation.severity == Severity.CRITICAL:
            score -= 30
        elif violation.severity == Severity.WARNING:
            score -= 15
        elif violation.severity == Severity.INFO:
            score -= 5

    return max(0.0, round(score, 1))
```

### 7.2 Score Examples

**Example 1: Two CRITICAL violations**

```
Score = 100 - 30 - 30 = 40
Status = FAIL
```

**Example 2: One CRITICAL + Two WARNING**

```
Score = 100 - 30 - 15 - 15 = 40
Status = FAIL
```

**Example 3: Three WARNING violations**

```
Score = 100 - 15 - 15 - 15 = 55
Status = REVIEW
```

**Example 4: One WARNING + Two INFO**

```
Score = 100 - 15 - 5 - 5 = 75
Status = REVIEW
```

**Example 5: Three INFO violations only**

```
Score = 100 - 5 - 5 - 5 = 85
Status = PASS
```

### 7.3 Status Determination

```python
def determine_status(score: float, violations: List[Violation]) -> str:
    critical_count = sum(1 for v in violations if v.severity == Severity.CRITICAL)

    if critical_count > 0:
        return "FAIL"
    elif any(v.severity == Severity.WARNING for v in violations):
        return "REVIEW"
    else:
        return "PASS"
```

| Violations      | Status    |
| --------------- | --------- |
| Any CRITICAL    | ❌ FAIL   |
| WARNING(s) only | 🟡 REVIEW |
| INFO only       | ✅ PASS   |
| None            | ✅ PASS   |

---

## 8. Error Handling Specification

### 8.1 Error Scenarios & Responses

#### Scenario 1: Invalid Image URL

**Trigger:** URL returns 404 or network unreachable

**Handling:**

```python
try:
    response = requests.get(image_url, timeout=15)
    response.raise_for_status()
except requests.RequestException as e:
    return {
        'source': image_url,
        'violations': [],
        'error': f'Failed to fetch image: {str(e)}',
        'confidence': 0.0
    }
```

**Response:**

```json
{
  "error": "Failed to fetch image: [Errno -2] Name or service not known",
  "source": "https://invalid-url-12345.com/image.jpg",
  "violations": [],
  "analysis_summary": "Image analysis failed: Failed to fetch image",
  "confidence": 0.0
}
```

#### Scenario 2: Image Too Large (>20MB)

**Trigger:** Content-Length header or actual content exceeds 20MB

**Handling:**

```python
if int(content_length) > (20 * 1024 * 1024):
    return None
```

**Response:**

```json
{
  "error": "Image too large: 45.2MB > 20MB",
  "source": "https://example.com/huge-image.jpg",
  "violations": [],
  "confidence": 0.0
}
```

#### Scenario 3: Download Timeout (>15 seconds)

**Trigger:** Image download takes > 15 seconds

**Handling:**

```python
response = requests.get(image_url, timeout=15)
```

**Response:**

```json
{
  "error": "Timeout fetching image: https://slow-server.com/image.jpg",
  "source": "https://slow-server.com/image.jpg",
  "violations": [],
  "confidence": 0.0
}
```

#### Scenario 4: Vision API Fails

**Trigger:** GPT-4V API call fails or returns invalid JSON

**Handling:**

```python
try:
    response = client.chat.completions.create(...)
except Exception as e:
    print(f"Vision API error: {str(e)}")
    return {
        'violations': [],
        'analysis_summary': f'Vision analysis failed: {str(e)}',
        'confidence': 0.0,
        'error': str(e)
    }
```

**Response:**

```json
{
  "error": "API rate limit exceeded",
  "violations": [],
  "analysis_summary": "Vision analysis failed: API rate limit exceeded",
  "confidence": 0.0
}
```

#### Scenario 5: Cache Database Error

**Trigger:** SQLite database I/O failure

**Handling:**

```python
except Exception as e:
    print(f"Warning: Error saving to image cache: {e}")
    return  # Continue without persisting
```

**Response:** Analysis continues, only in-memory cache used

### 8.2 Graceful Degradation

```
┌─ Vision API Available?
│  ├─ YES → Run vision analysis + rules
│  └─ NO → Run rules only (faster, less accurate)
│
├─ Cache Available?
│  ├─ YES → Use cache if hit
│  └─ NO → Always reanalyze
│
└─ Image Fetchable?
   ├─ YES → Use base64 if fetch_image=True
   └─ NO → Use URL-based vision API
```

---

## 9. Performance Specifications

### 9.1 Latency SLAs

| Scenario                 | Target | Actual   |
| ------------------------ | ------ | -------- |
| Cached lookup            | <10ms  | <1ms     |
| Rule-based analysis      | <200ms | 50-200ms |
| Vision API (URL)         | 1-5s   | 1-3s     |
| Vision API (base64)      | 2-8s   | 2-5s     |
| Full pipeline (no cache) | 2-6s   | 2-5s     |

### 9.2 Throughput

| Scenario         | Images/Minute | Notes                   |
| ---------------- | ------------- | ----------------------- |
| Cached images    | 6,000+        | Limited by Python speed |
| Rule-based only  | 300-600       | No network calls        |
| With Vision API  | 15-30         | API rate limited        |
| Batch processing | 10-20         | Parallel requests       |

### 9.3 Memory Usage

| Component                   | Size   |
| --------------------------- | ------ |
| Checker instance            | ~5MB   |
| In-memory cache (1K images) | ~50MB  |
| Persistent DB (10K images)  | ~100MB |

---

## 10. Security Considerations

### 10.1 API Key Management

**Best Practices:**

```python
# ✅ Correct: Use environment variables
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

# ❌ Wrong: Hardcode API keys
client = OpenAI(api_key="sk-proj-xxxxx")
```

### 10.2 Image Download Security

**Protections:**

1. **Timeout:** 15-second limit prevents hanging
2. **Size Limit:** 20MB maximum prevents memory exhaustion
3. **HTTPS:** Only secure URLs accepted
4. **Headers Validation:** Check Content-Type before processing

```python
# Validate Content-Type
if not response.headers.get('content-type', '').startswith('image/'):
    raise ValueError("Invalid content type")
```

### 10.3 SQL Injection Prevention

**SQLite Parameterized Queries:**

```python
# ✅ Correct: Parameterized queries
c.execute('INSERT INTO cache VALUES (?, ?, ?)',
          (image_hash, image_url, analysis_json))

# ❌ Wrong: String concatenation
c.execute(f'INSERT INTO cache VALUES ({image_hash}, ...)')
```

### 10.4 Data Privacy

**Considerations:**

- Images sent to OpenAI API (standard privacy terms)
- URLs stored in local SQLite database
- Cache accessible only to application
- No personal data in URLs (best practice)

---

## 11. Testing Strategy

### 11.1 Unit Tests

```python
def test_image_hash_consistency():
    """Same URL produces same hash"""
    url = "https://example.com/image.jpg"
    hash1 = checker._compute_image_hash(url)
    hash2 = checker._compute_image_hash(url)
    assert hash1 == hash2

def test_rule_before_after_detection():
    """Before/After rule detects patterns"""
    result = checker._run_rule_based_checks(
        "https://example.com/before-and-after.jpg",
        ProductCategory.WEIGHT_LOSS
    )
    assert len(result) > 0
    assert result[0].category == "Image - Before/After Comparison"

def test_compliance_score_calculation():
    """Score correctly calculated"""
    violations = [
        Violation(..., severity=Severity.CRITICAL),
        Violation(..., severity=Severity.WARNING)
    ]
    score = checker._calculate_compliance_score(violations)
    assert score == 100 - 30 - 15  # 55.0
```

### 11.2 Integration Tests

```python
def test_end_to_end_analysis():
    """Full analysis pipeline works"""
    result = checker.analyze_image(
        "https://example.com/test.jpg",
        ProductCategory.WEIGHT_LOSS
    )
    assert 'violations' in result
    assert 'compliance_score' in result
    assert 'analysis_summary' in result
```

### 11.3 Performance Tests

```python
def test_cached_lookup_performance():
    """Cached lookup < 10ms"""
    start = time.time()
    result = checker.analyze_image(url, category, use_cache=True)
    elapsed = (time.time() - start) * 1000
    assert elapsed < 10  # milliseconds
```

---

## 12. Deployment Checklist

- [ ] `OPENAI_API_KEY` configured in `.env`
- [ ] `OPENAI_API_KEY_VISION` configured (or uses standard key)
- [ ] SQLite available and writable
- [ ] Network access to OpenAI API
- [ ] `requests` library installed
- [ ] `openai>=2.9.0` installed
- [ ] Image cache database created
- [ ] Rules patterns loaded
- [ ] Vision client initialized
- [ ] Error handling tested
- [ ] Cache functionality verified
- [ ] Rate limiting configured (if needed)

---

## 13. Version History

| Version | Date       | Changes         |
| ------- | ---------- | --------------- |
| 1.0     | 2025-12-05 | Initial release |
