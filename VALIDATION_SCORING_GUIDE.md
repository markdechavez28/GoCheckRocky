# Enhanced Compliance Validation System

## Overview

Your compliance engine now features **platform-aware scoring** and **category-specific LLM analysis**. This means the system adjusts its validation strictness based on which platform the ad will be published on, and the LLM checks whether marketing copy is truly relevant to the specific product category.

---

## Key Enhancements

### 1. Platform Strictness-Aware Scoring

The compliance score now varies based on platform requirements:

- **Score Calculation**: `Score = 100.0 - (violations × platform_weighted_penalties)`
- **Strictness Multiplier**: Calculated from platform's strictness level (1-10)
- **Weight Adjustment**: `multiplier = strictness / 5.0`

#### Platform Strictness Levels (from policies.json)

```
Meta         → 10 (Very Strict)
Facebook     → 10 (Very Strict)
Instagram    → 9  (Very Strict)
Google Ads   → 8  (Strict)
TikTok       → 8  (Strict)
```

#### Example: Impact on Scoring with 1 CRITICAL Violation

| Strictness   | Label   | Multiplier | Penalty | Final Score |
| ------------ | ------- | ---------- | ------- | ----------- |
| 3 (Lenient)  | Low     | 0.6x       | 18.0    | 82.0        |
| 5 (Medium)   | Medium  | 1.0x       | 30.0    | 70.0        |
| 8 (Strict)   | High    | 1.6x       | 48.0    | 52.0        |
| 10 (Maximum) | Maximum | 2.0x       | 60.0    | 40.0        |

**What this means**: The same marketing copy will get a higher score on TikTok (strictness 8) than on Meta (strictness 10).

---

### 2. Category-Specific LLM Analysis

The LLM now receives detailed context about the product category and validates three key aspects:

#### Category Fit Validation

Before checking violations, the LLM verifies:

1. **RELEVANT**: Is the copy specific to this product category, not generic health claims?
2. **CONTEXTUAL**: Does it address actual needs/concerns of this product category?
3. **HELPFUL**: Is the message genuinely useful for this specific product?
4. **NOT MISLEADING**: Does it accurately reflect what this category's products can do?

#### Category-Specific Guidelines

Each product category gets tailored analysis:

```python
# Example: ED (Erectile Dysfunction)
Category: ED
Required Disclaimers: "Consult your doctor", "Results may vary"
Sensitivity Level: HIGH

# The LLM will check if marketing copy:
- Addresses ED-specific concerns (not generic wellness)
- Includes required disclaimers
- Avoids overpromising results
- Maintains appropriate tone for sensitive topic
- Provides helpful, actionable messaging
```

#### Category Relevance Violations

If the LLM detects that copy is NOT category-specific:

- **NO fit** → WARNING severity
- **PARTIAL fit** → INFO severity
- **YES fit** → No category relevance violation added

---

### 3. Updated Scoring Method

The `calculate_compliance_score()` method now accepts platform information:

```python
# OLD WAY (no context)
score = compliance_gate.calculate_compliance_score(violations)

# NEW WAY (platform-aware)
score = compliance_gate.calculate_compliance_score(
    violations,
    platform=Platform.META,      # or pass None to use platform from submission
    strictness=None              # or pass specific strictness level (1-10)
)
```

---

## How It Works End-to-End

### 1. Text Analysis Flow

```
Marketing Copy → Rule-Based Checks
              ↓
              → Missing Disclaimers (category-specific)
              ↓
              → LLM Analysis (with category context)
              ↓
              → Violations List
```

### 2. Score Calculation

```
Violations → Apply Platform Strictness Multiplier
         ↓
         → Calculate Penalty
         ↓
         → Score = 100 - Penalty
         ↓
         → Final Score (0-100)
```

### 3. LLM Prompting

The LLM now receives:

- Platform name and strictness level
- Product category
- Required disclaimers for this category
- Specific instructions to validate category relevance
- Guidance on category-specific concerns

---

## Example: Different Platforms, Same Copy

**Marketing Copy**: "This product helps with hair growth. Results may vary."
**Category**: HAIR_LOSS

| Platform   | Strictness | Violations | Base Penalty | Multiplier | Final Score |
| ---------- | ---------- | ---------- | ------------ | ---------- | ----------- |
| TikTok     | 8          | 1          | 30           | 1.6x       | 52.0        |
| Google Ads | 8          | 1          | 30           | 1.6x       | 52.0        |
| Instagram  | 9          | 1          | 30           | 1.8x       | 46.0        |
| Facebook   | 10         | 1          | 30           | 2.0x       | 40.0        |
| Meta       | 10         | 1          | 30           | 2.0x       | 40.0        |

**Result**: Same copy gets DIFFERENT scores depending on platform strictness!

---

## Category-Specific Example

**Copy**: "Feel better and more energetic with our new wellness product."
**Problem**: Generic, not specific to any single category

| Category    | Required Disclaimers                      | LLM Finding                 | Status |
| ----------- | ----------------------------------------- | --------------------------- | ------ |
| ED          | "Consult your doctor", "Results may vary" | NOT relevant to ED          | FAIL   |
| Weight Loss | "Results may vary", "Consult your doctor" | NOT relevant to Weight Loss | FAIL   |
| Hair Loss   | "Results may vary", "Consult your doctor" | NOT relevant to Hair Loss   | FAIL   |
| Skin Care   | "Results may vary"                        | PARTIALLY relevant          | REVIEW |

**Result**: Generic copy fails across all categories; LLM detects lack of category specificity!

---

## Practical Benefits

### For Platform Managers

- **Know your compliance baseline**: Different platforms have different standards
- **Smarter recommendations**: Get platform-specific feedback
- **Reduce rejection risk**: Meta/Facebook compliance is stricter than TikTok

### For Marketing Teams

- **Category guidance**: LLM ensures copy addresses the right audience
- **Relevant messaging**: Marketing must be specific, not generic
- **Compliant from the start**: Category-specific disclaimers are enforced

### For Compliance Officers

- **Audit trail**: Platform strictness is recorded in reports
- **Consistency**: Same violations weighted equally across contexts
- **Category enforcement**: Required disclaimers are category-specific

---

## Testing the System

Run the validation test to see it in action:

```bash
python test_validation_scoring.py
```

This demonstrates:

1. ✓ Platform strictness affects penalty weights
2. ✓ Category-specific LLM analysis detects relevance issues
3. ✓ Required disclaimers are category-specific
4. ✓ Scores are adjusted based on platform requirements
5. ✓ Recommendations are contextual to platform and category

---

## Files Modified

- `backend/compliance_engine.py`

  - Enhanced `calculate_compliance_score()` with platform awareness
  - Improved `analyze_with_llm()` with category-specific prompting
  - Updated `analyze_text()` documentation
  - Updated `check_submission()` to pass platform context

- `test_validation_scoring.py` (NEW)
  - Comprehensive test suite demonstrating the enhanced system
  - Tests for platform strictness impact
  - Tests for category-specific analysis
  - Tests for contextual recommendations
  - Penalty weight analysis

---

## Configuration

Platform strictness levels are configured in `data/policies.json`:

```json
{
  "platforms": [
    { "id": "META", "name": "Meta", "strictness": 10 },
    { "id": "FACEBOOK", "name": "Facebook", "strictness": 10 },
    { "id": "INSTAGRAM", "name": "Instagram", "strictness": 9 },
    { "id": "GOOGLE_ADS", "name": "Google Ads", "strictness": 8 },
    { "id": "TIKTOK", "name": "TikTok", "strictness": 8 }
  ]
}
```

Product categories and their required disclaimers are also in `policies.json`:

```json
{
  "product_categories": [
    {
      "id": "ED",
      "name": "Erectile Dysfunction",
      "sensitivity_level": "HIGH",
      "required_disclaimers": ["Consult your doctor", "Results may vary"],
      "philippines_note": "Highly sensitive - use clinical tone"
    }
  ]
}
```

---

## API Integration

When checking submissions via the API:

```python
# POST /api/check-ad
{
  "marketing_copy": "Our product helps with hair growth safely and naturally.",
  "platform": "META",           # Platform affects scoring multiplier
  "product_category": "HAIR_LOSS",  # Category guides LLM analysis
  "image": "<file>"
}

# Response includes:
{
  "compliance_score": 65.5,     # Adjusted by platform strictness
  "status": "REVIEW",
  "violations": [
    {
      "category": "LLM Analysis - Category Specific",
      "severity": "WARNING",
      "description": "Copy should be more specific to hair loss..."
    }
  ]
}
```

---

## Summary

Your compliance validation system now:

- ✅ Adjusts strictness based on platform requirements
- ✅ Validates category relevance in marketing copy
- ✅ Applies category-specific disclaimers
- ✅ Provides platform and category-aware recommendations
- ✅ Gives actionable feedback for improvement
