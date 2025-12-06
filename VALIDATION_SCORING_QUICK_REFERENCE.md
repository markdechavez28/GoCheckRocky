# Validation Scoring - Quick Reference Card

## Platform Strictness Multipliers

```
Strictness  Platform          Multiplier  1 CRITICAL Penalty  Score
   1       (Hypothetical)      0.2x         6.0                94.0
   3       (Hypothetical)      0.6x        18.0                82.0
   5       (Medium/Default)    1.0x        30.0                70.0
   7       (Hypothetical)      1.4x        42.0                58.0
   8       TikTok/Google Ads   1.6x        48.0                52.0
   9       Instagram           1.8x        54.0                46.0
  10       Meta/Facebook       2.0x        60.0                40.0
```

## Category-Specific Validation

```python
# Category → Required Disclaimers
ED              → ["Consult your doctor", "Results may vary"]
Prostate        → ["Consult your doctor"]
Sexual Wellness → ["Consult your doctor", "Results may vary"]
Weight Loss     → ["Results may vary", "Consult your doctor"]
Hair Loss       → ["Results may vary", "Consult your doctor"]
Skin Care       → ["Results may vary"]
Muscle Building → ["Results require diet and exercise"]
Anti-Aging Men  → ["Results may vary"]
Sperm Health    → ["Consult fertility specialist"]
```

## Scoring Quick Guide

```
Platform          Strictness   Base Score   +1 CRITICAL   Final Score
TikTok                8           100          -48.0          52.0
Google Ads            8           100          -48.0          52.0
Instagram             9           100          -54.0          46.0
Facebook             10           100          -60.0          40.0
Meta                 10           100          -60.0          40.0
```

## Category Fit Assessment

```
LLM Response      Severity    Action
─────────────────────────────────────
YES              —            OK (no violation)
PARTIAL          INFO         Add category guidance
NO               WARNING      Fix category relevance
UNKNOWN          INFO         Check LLM response
```

## Base Penalty Weights

```
Violation Severity    Base Weight    @ Strictness 8    @ Strictness 10
CRITICAL                30             48.0              60.0
WARNING                 15             24.0              30.0
INFO                     5              8.0              10.0
```

## Code Usage Patterns

### Initialize

```python
gate = ComplianceGate()
```

### Get Platform Strictness

```python
strictness = gate.policy_engine.get_platform_strictness(Platform.META)
# Returns: 10
```

### Get Category Disclaimers

```python
disclaimers = gate.policy_engine.get_required_disclaimers(ProductCategory.ED)
# Returns: ["Consult your doctor", "Results may vary"]
```

### Calculate Score (Platform-Aware)

```python
score = gate.calculate_compliance_score(
    violations,
    platform=Platform.META
)
```

### Analyze Text (Category-Specific)

```python
violations = gate.text_checker.analyze_text(
    marketing_copy,
    Platform.META,
    ProductCategory.ED
)
```

### Full Submission Check

```python
submission = AdSubmission(
    marketing_copy="...",
    platform=Platform.META,
    product_category=ProductCategory.ED
)
report = gate.check_submission(submission)
# Score = platform-aware
# Violations = category-specific
```

## Violation Categories

```
Type                              Severity      Example
─────────────────────────────────────────────────────
Prohibited Claims                CRITICAL      "Cure" claim detected
Missing Disclaimer               CRITICAL      Missing "Results may vary"
LLM Analysis                     CRITICAL      Unsubstantiated claims
LLM Analysis - Category Specific WARNING       Copy not ED-specific
Category Relevance               WARNING/INFO  Generic vs specific copy
Best Practice                    INFO          Superlative language
```

## Status Determination

```
IF any CRITICAL violations:  Status = FAIL
ELSE IF any WARNING violations: Status = REVIEW
ELSE:                        Status = PASS
```

## API Request/Response

### Request (POST /api/check-ad)

```json
{
  "marketing_copy": "string",
  "platform": "META|FACEBOOK|INSTAGRAM|GOOGLE_ADS|TIKTOK",
  "product_category": "ED|WEIGHT_LOSS|HAIR_LOSS|SKIN_CARE|...",
  "image": "file"
}
```

### Response

```json
{
  "compliance_score": 65.5,
  "status": "REVIEW",
  "violations": [
    {
      "severity": "CRITICAL|WARNING|INFO",
      "category": "string",
      "policy_reference": "string",
      "violation_description": "string",
      "suggested_fix": "string"
    }
  ]
}
```

## File Locations

| File                                   | Purpose                         |
| -------------------------------------- | ------------------------------- |
| `backend/compliance_engine.py`         | Core implementation             |
| `data/policies.json`                   | Strictness + disclaimers config |
| `test_validation_scoring.py`           | Test suite                      |
| `VALIDATION_SCORING_GUIDE.md`          | Detailed guide                  |
| `VALIDATION_SCORING_CODE_REFERENCE.md` | Technical docs                  |

## Common Issues & Fixes

```
Issue: Score seems too low
→ Check platform strictness (default 5, max 10)
→ Meta/Facebook stricter than TikTok

Issue: Missing category violations
→ Ensure "category_fit" in LLM response
→ Check if copy is actually generic

Issue: Disclaimers not enforced
→ Verify category in required_disclaimers list
→ Check text matching (case-sensitive)

Issue: LLM quota exceeded
→ System uses mock response (see code)
→ For testing, use test_validation_scoring.py
```

## Key Formulas

```
Multiplier = Strictness / 5.0

Adjusted Weight = Base Weight × Multiplier

Total Penalty = Σ(violation_weight × multiplier)

Score = max(0.0, 100.0 - total_penalty)
```

## Example: ED Copy on Different Platforms

```
Copy: "Our ED product helps improve function. Consult your doctor."

TikTok (8):
  - Violations: 1 CRITICAL (overpromising)
  - Penalty: 30 × 1.6 = 48.0
  - Score: 100 - 48 = 52.0 ✓

Meta (10):
  - Violations: 1 CRITICAL (overpromising)
  - Penalty: 30 × 2.0 = 60.0
  - Score: 100 - 60 = 40.0 ✗
```

## Example: Generic Copy on Categories

```
Copy: "Feel better with our wellness product!"

ED Category:
  - LLM: category_fit = "NO"
  - Added violation: WARNING "Category Relevance"

Weight Loss Category:
  - LLM: category_fit = "NO"
  - Added violation: WARNING "Category Relevance"

Hair Loss Category:
  - LLM: category_fit = "NO"
  - Added violation: WARNING "Category Relevance"
```

## Testing Command

```bash
python test_validation_scoring.py
```

Output shows:

- ✓ Penalty weight analysis
- ✓ Platform strictness impact
- ✓ Category-specific violations
- ✓ Contextual recommendations

## Summary

✅ Scoring adjusted by platform strictness (1-10)
✅ LLM validates category relevance
✅ Disclaimers enforced per category
✅ Weights scale with platform requirements
✅ Comprehensive testing included
