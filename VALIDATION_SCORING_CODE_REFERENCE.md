# Validation Scoring - Code Reference

## Platform-Aware Score Calculation

### Function Signature

```python
def calculate_compliance_score(
    self,
    violations: List[Violation],
    platform: Platform = None,
    strictness: int = None
) -> float:
```

### How It Works

1. **Get Platform Strictness**

   ```python
   if strictness is None:
       if platform:
           strictness = self.policy_engine.get_platform_strictness(platform)
       else:
           strictness = 5  # Default (medium)
   ```

2. **Calculate Strictness Multiplier**

   ```python
   strictness_multiplier = strictness / 5.0
   # At strictness=5: multiplier = 1.0 (baseline)
   # At strictness=10: multiplier = 2.0 (twice as strict)
   # At strictness=3: multiplier = 0.6 (more lenient)
   ```

3. **Apply Multiplier to Weights**

   ```python
   critical_weight = 30 * strictness_multiplier
   warning_weight = 15 * strictness_multiplier
   info_weight = 5 * strictness_multiplier
   ```

4. **Calculate Total Penalty**

   ```python
   total_penalty = 0
   for violation in violations:
       if CRITICAL:
           total_penalty += critical_weight
       elif WARNING:
           total_penalty += warning_weight
       elif INFO:
           total_penalty += info_weight
   ```

5. **Compute Score**
   ```python
   score = max(0.0, 100.0 - total_penalty)
   return round(score, 1)
   ```

### Usage Examples

```python
# Let system look up platform strictness
score = gate.calculate_compliance_score(violations, platform=Platform.META)

# Use explicit strictness level
score = gate.calculate_compliance_score(violations, strictness=8)

# Default to medium strictness
score = gate.calculate_compliance_score(violations)
```

---

## Category-Specific LLM Analysis

### Enhanced Prompting

The LLM now receives:

```python
prompt = f"""
PLATFORM: {platform.value} (Strictness: {strictness_label} - level {platform_strictness}/10)
PRODUCT CATEGORY: {category.value}
REQUIRED DISCLAIMERS: {disclaimers_text}

=== CATEGORY-SPECIFIC ANALYSIS ===
1. RELEVANT to {category.value} specifically - not generic health claims
2. CONTEXTUAL - does it address actual needs/concerns of {category.value}?
3. HELPFUL - is message genuinely useful for {category.value} products?
4. NOT MISLEADING - does it accurately reflect {category.value} capabilities?
"""
```

### Category Fit Detection

The LLM returns one of three category fit values:

```python
category_fit = data.get("category_fit", "UNKNOWN")

if category_fit.upper() == "NO":
    # Add WARNING violation - copy not relevant to category
    violations.append(Violation(
        severity=Severity.WARNING,
        category="Category Relevance",
        description=f"Marketing copy is not relevant to {category.value} products..."
    ))

elif category_fit.upper() == "PARTIAL":
    # Add INFO violation - some parts aren't category-specific
    violations.append(Violation(
        severity=Severity.INFO,
        category="Category Relevance",
        description=f"Some parts are not specific to {category.value}..."
    ))

# "YES" = no category relevance violation added
```

### Example LLM Response

```json
{
  "violations": [
    {
      "text": "Get results in weeks",
      "issue": "ED products cannot guarantee specific timeline",
      "severity": "CRITICAL",
      "fix": "Change to: 'Many users report improvements, but results vary'",
      "policy": "Healthcare Marketing Policy",
      "category_relevant": true
    }
  ],
  "overall_assessment": "Copy has ED-specific language but overpromises results",
  "category_fit": "YES"
}
```

---

## Integration in Check Submission

### Before (No Context)

```python
def check_submission(self, submission: AdSubmission, image_data=None, image_media_type="image/jpeg"):
    violations = []

    # Text analysis
    violations.extend(self.text_checker.analyze_text(
        submission.marketing_copy,
        submission.platform,
        submission.product_category
    ))

    # Score calculation (no platform awareness)
    score = self.calculate_compliance_score(violations)

    return ComplianceReport(...)
```

### After (With Platform Awareness)

```python
def check_submission(self, submission: AdSubmission, image_data=None, image_media_type="image/jpeg"):
    violations = []

    # Text analysis (includes category-specific LLM checks)
    violations.extend(self.text_checker.analyze_text(
        submission.marketing_copy,
        submission.platform,
        submission.product_category
    ))

    # Score calculation (platform-aware with strictness multiplier)
    score = self.calculate_compliance_score(
        violations,
        platform=submission.platform,
        strictness=None
    )

    return ComplianceReport(...)
```

---

## Penalty Weight Examples

### Scenario 1: 1 CRITICAL Violation

| Platform | Strictness | Multiplier | Penalty | Score |
| -------- | ---------- | ---------- | ------- | ----- |
| TikTok   | 8          | 1.6x       | 48.0    | 52.0  |
| Meta     | 10         | 2.0x       | 60.0    | 40.0  |

### Scenario 2: 1 WARNING + 1 INFO

| Platform   | Strictness | Calculation                       | Score |
| ---------- | ---------- | --------------------------------- | ----- |
| TikTok (8) | 1.6x       | 100 - (15×1.6 + 5×1.6) = 100 - 32 | 68.0  |
| Meta (10)  | 2.0x       | 100 - (15×2.0 + 5×2.0) = 100 - 40 | 60.0  |

---

## Validation Flow Chart

```
Submission
    ↓
[Text Analysis]
    ├→ Rule-based checks (prohibited claims, missing disclaimers)
    └→ LLM Analysis (with category context)
        ├→ Semantic violations
        ├→ Category relevance check
        └→ Contextual appropriateness
    ↓
[Score Calculation]
    ├→ Get platform strictness
    ├→ Calculate multiplier
    ├→ Apply to violation weights
    └→ Calculate final score
    ↓
[Status Determination]
    ├→ CRITICAL violations → FAIL
    ├→ WARNING violations → REVIEW
    └→ No issues → PASS
    ↓
[Generate Recommendations]
    ├→ Contextual to platform
    └→ Category-specific
    ↓
[ComplianceReport]
```

---

## Key Differences: Old vs New

| Aspect                   | Old System              | New System                                          |
| ------------------------ | ----------------------- | --------------------------------------------------- |
| **Score Calculation**    | Fixed weights           | Platform-aware weights                              |
| **LLM Prompting**        | Generic health analysis | Category-specific analysis                          |
| **Disclaimers**          | Generic checks          | Category-specific requirements                      |
| **Violation Categories** | "LLM Analysis"          | "LLM Analysis" + "LLM Analysis - Category Specific" |
| **Platform Context**     | Not considered          | Strictness multiplier applied                       |
| **Category Validation**  | Content check only      | Relevance + contextual check                        |

---

## Testing

The `test_validation_scoring.py` file includes:

### Test 1: Penalty Weight Analysis

Shows how multipliers change with strictness levels

### Test 2: Platform Strictness Impact

Same copy scored on different platforms

### Test 3: Category-Specific LLM Analysis

Generic copy tested against different categories

### Test 4: Contextual Recommendations

Platform-specific feedback for the same violation

---

## Performance Considerations

- **Strictness lookup**: O(n) where n = number of platforms (typically 5)
- **LLM call**: ~3-5 seconds (network bound, not calculation bound)
- **Score calculation**: O(v) where v = number of violations (typically < 20)
- **Total per submission**: Dominated by LLM API call

No performance degradation from enhancements - calculations are minimal!

---

## Configuration Reference

### Strictness Levels

```python
# From policies.json
Platform Strictness Map:
- Meta: 10 (maximum)
- Facebook: 10 (maximum)
- Instagram: 9 (very high)
- Google Ads: 8 (high)
- TikTok: 8 (high)
```

### Category Requirements

```python
# From policies.json - product_categories
Each category specifies:
- sensitivity_level: HIGH, MEDIUM
- required_disclaimers: [] list
- philippines_note: Regional guidance
```

---

## Debugging

To see strictness multiplier in action:

```python
gate = ComplianceGate()
strictness = gate.policy_engine.get_platform_strictness(Platform.META)  # Returns 10
multiplier = strictness / 5.0  # Returns 2.0
penalty = 30 * multiplier  # Returns 60.0
score = 100 - penalty  # Returns 40.0
```

To see category fit detection:

```python
violations = gate.text_checker.analyze_text(
    "Generic health copy",
    Platform.META,
    ProductCategory.ED
)
# Look for violations with category="Category Relevance"
```
