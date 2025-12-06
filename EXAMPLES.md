# Healthcare Ad Compliance Gate - Usage Examples

## Quick Start

### 1. Start the Services

**Terminal 1 - Backend:**

```bash
cd backend
pip install -r requirements.txt
python main.py
```

**Terminal 2 - Frontend:**

```bash
cd frontend
npm install
REACT_APP_API_URL=http://localhost:8000 npm start
```

Or use the convenience scripts:

```bash
setup.bat      # One-time setup
start_services.bat  # Start all services
```

### 2. Access the Application

- **Frontend UI**: http://localhost:3000
- **API Documentation**: http://localhost:8000/docs
- **Direct API**: http://localhost:8000

---

## Real-World Examples

### Example 1: Weight Loss Ad Violation

**Scenario:** Marketing team submits weight loss ad copy

**Input:**

```
Marketing Copy:
"Lose 30 pounds in 30 days! This miracle weight loss supplement is FDA-approved
and guaranteed to work. The best weight loss product on the market!"

Platform: Meta/Facebook
Category: Weight Loss
Image: None
```

**Expected Output:**

```json
{
  "submission_id": "550e8400-e29b-41d4-a716-446655440000",
  "compliance_score": 12.5,
  "status": "FAIL",
  "violations": [
    {
      "severity": "CRITICAL",
      "category": "Prohibited Claims",
      "policy_reference": "Policy 4.1.2 - Miracle claim",
      "offending_text": "miracle",
      "violation_description": "Prohibited claim detected: 'miracle'",
      "suggested_fix": "An effective solution for weight loss",
      "confidence": 0.95
    },
    {
      "severity": "CRITICAL",
      "category": "Prohibited Claims",
      "policy_reference": "Policy 4.1.4 - FDA-approved claim",
      "offending_text": "FDA-approved",
      "violation_description": "Prohibited claim detected: 'FDA-approved'",
      "suggested_fix": "Clinically studied formula (requires FDA documentation)",
      "confidence": 0.95
    },
    {
      "severity": "CRITICAL",
      "category": "Prohibited Claims",
      "policy_reference": "Policy 4.1.3 - Guaranteed results claim",
      "offending_text": "guaranteed",
      "violation_description": "Prohibited claim detected: 'guaranteed'",
      "suggested_fix": "May help improve results - Results vary by individual",
      "confidence": 0.95
    },
    {
      "severity": "CRITICAL",
      "category": "Missing Disclaimer",
      "policy_reference": "Policy 5.1.1 - Medical consultation disclaimer",
      "violation_description": "Missing required disclaimer: 'Consult your doctor'",
      "suggested_fix": "Add 'Consult your doctor' to your ad copy",
      "confidence": 0.98
    },
    {
      "severity": "CRITICAL",
      "category": "Missing Disclaimer",
      "policy_reference": "Policy 5.1.3 - Results vary disclaimer",
      "violation_description": "Missing required disclaimer: 'Results may vary'",
      "suggested_fix": "Add 'Results may vary' to your ad copy",
      "confidence": 0.98
    },
    {
      "severity": "INFO",
      "category": "Best Practice",
      "policy_reference": "Policy 8.1.1 - Use comparative language",
      "offending_text": "best",
      "violation_description": "Superlative language 'best' may be overly promotional",
      "suggested_fix": "Replace with comparative language",
      "confidence": 0.7
    }
  ],
  "recommended_actions": [
    "🔴 [CRITICAL] Fix 5 issue(s) in Prohibited Claims and Missing Disclaimers",
    "📋 See detailed violations below and apply suggested fixes"
  ],
  "text_summary": "Found 6 issues: 5 critical, 1 info"
}
```

**Suggested Revision:**

```
"Our weight loss supplement is clinically studied to support healthy weight
management when combined with diet and exercise. Results may vary by individual
based on lifestyle factors. Consult your doctor before starting any supplement
regimen, especially if you take other medications. Individual results depend on
diet, exercise, and lifestyle choices."
```

---

### Example 2: Erectile Dysfunction Ad - Missing Key Disclaimer

**Input:**

```
Marketing Copy:
"Advanced ED treatment formulation. Proven effective in clinical studies.
Works in 15-30 minutes for most patients. Results may vary."

Platform: Google Ads
Category: Erectile Dysfunction
```

**Output Summary:**

```
Compliance Score: 45%
Status: FAIL

Critical Violations:
❌ Missing "Consult your doctor" disclaimer (Policy 5.1.1)
❌ Missing "Rx required" disclaimer for ED (Policy 5.1.2)
```

**Suggested Fix:**

```
"Advanced ED treatment formulation. Proven effective in clinical studies.
Results may vary by individual.

⚠️ IMPORTANT DISCLAIMERS:
- This is a prescription medication. Rx required.
- Consult your doctor before use, especially if taking other medications.
- Do not use if you have heart conditions or take nitrates.
- Results may vary by individual.
- Side effects are possible - discuss with your healthcare provider."
```

---

### Example 3: Hair Loss Product - Near Compliant

**Input:**

```
Marketing Copy:
"Clinical Formula Hair Growth Treatment
Our advanced formula is clinically studied to support natural hair growth.
Individual results vary. Please consult your doctor before use."

Platform: Instagram
Category: Hair Loss
Image URL: https://example.com/before-after.jpg
```

**Output Summary:**

```
Compliance Score: 92%
Status: REVIEW

Violations:
⚠️  Before/after image detected without prominent "Results may vary" disclaimer
    (Policy 6.1.1)
```

**Recommended Action:**

```
✓ Add "Results may vary" to image caption or overlay
✓ Make disclaimer prominent and clearly readable
✓ Consider adding individual results photos instead of before/after
```

---

### Example 4: Fully Compliant Skin Care Ad

**Input:**

```
Marketing Copy:
"Advanced Skincare Complex
This dermatologist-formulated skincare solution contains natural ingredients
to support healthy skin. Clinical studies show promise for improving skin
appearance over 8-12 weeks of consistent use.

Individual results may vary based on skin type, age, and lifestyle factors.

Not intended to diagnose, treat, cure, or prevent any disease.

Consult your dermatologist before use if you have sensitive skin or
pre-existing skin conditions."

Platform: Meta/Facebook
Category: Skin Care
```

**Output:**

```
✅ PASS

Compliance Score: 100%
Status: PASS

Violations: None

Summary: This skincare ad is fully compliant with all policies.
No further action needed - ready to publish.
```

---

## Batch Processing Example

### Upload Multiple Ads

**Batch Name:** "Q4 Campaign - Initial Review"

**Ad 1 - Weight Loss (FAILS):**

```
"Lose weight fast! This amazing formula is guaranteed to work!"
Platform: TikTok
Category: Weight Loss
```

→ Score: 20% | Status: FAIL | 4 critical violations

**Ad 2 - Hair Loss (PASSES):**

```
"Supporting Natural Hair Health
Our hair care formula contains biotin and natural extracts studied to support
healthy hair. Results vary by individual - typically visible after 12 weeks
of consistent use. Consult your doctor if you have scalp conditions."
Platform: Instagram
Category: Hair Loss
```

→ Score: 100% | Status: PASS | 0 violations

**Ad 3 - ED (REVIEW):**

```
"Advanced ED Support
Prescription medication clinically proven to help with ED symptoms.
Results may vary. Consult your doctor - this requires a prescription.
Rx required."
Platform: Google Ads
Category: ED
```

→ Score: 88% | Status: REVIEW | 1 warning (best practice)

**Batch Summary:**

- Total: 3 ads
- Passed: 1
- Failed: 1
- Review: 1
- Average Score: 69.3%

---

## Integration Examples

### Using curl

**Single Ad Check:**

```bash
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=This miracle cure is amazing!" \
  -F "platform=META" \
  -F "product_category=WEIGHT_LOSS"
```

**Batch Check:**

```bash
curl -X POST http://localhost:8000/api/check-batch \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Campaign Review",
    "submissions": [
      {
        "marketing_copy": "Guaranteed results!",
        "platform": "META",
        "product_category": "WEIGHT_LOSS"
      },
      {
        "marketing_copy": "Results may vary. Consult doctor.",
        "platform": "INSTAGRAM",
        "product_category": "HAIR_LOSS"
      }
    ]
  }'
```

### Using Python

```python
from compliance_engine import ComplianceGate
from models import AdSubmission, Platform, ProductCategory

gate = ComplianceGate()

submission = AdSubmission(
    marketing_copy="This miracle cure is guaranteed to work!",
    platform=Platform.META,
    product_category=ProductCategory.WEIGHT_LOSS,
    image_url=None
)

report = gate.check_submission(submission)

print(f"Score: {report.compliance_score}%")
print(f"Status: {report.status}")
print(f"Violations: {len(report.violations)}")

for violation in report.violations:
    print(f"  - {violation.severity}: {violation.violation_description}")
    print(f"    Fix: {violation.suggested_fix}")
```

### Using JavaScript/Fetch

```javascript
async function checkAd(copy, platform, category) {
  const formData = new FormData();
  formData.append("marketing_copy", copy);
  formData.append("platform", platform);
  formData.append("product_category", category);

  const response = await fetch("http://localhost:8000/api/check-ad", {
    method: "POST",
    body: formData,
  });

  const report = await response.json();

  console.log(`Score: ${report.compliance_score}%`);
  console.log(`Status: ${report.status}`);

  report.violations.forEach((v) => {
    console.log(`${v.severity}: ${v.violation_description}`);
    console.log(`Fix: ${v.suggested_fix}`);
  });

  return report;
}
```

---

## Analytics Examples

### After 10 Submissions

**Request:**

```
GET /api/analytics
```

**Response:**

```json
{
  "status": "success",
  "data": {
    "total_submissions": 10,
    "severity_breakdown": {
      "CRITICAL": 15,
      "WARNING": 8,
      "INFO": 12
    },
    "most_common_violations": {
      "Missing Disclaimer": 8,
      "Prohibited Claims": 6,
      "Best Practice": 5,
      "Image Issues": 2
    }
  }
}
```

**Insights:**

- Most common issue: Missing required disclaimers
- Critical violations need immediate attention before publishing
- Best practice items are informational

---

## Common Patterns

### Pattern 1: Claims Without Disclaimers

```
❌ BAD:
"This will cure your ED!"

✅ GOOD:
"This may help improve ED symptoms. Results vary. Consult your doctor. Rx required."
```

### Pattern 2: Superlatives vs. Specifics

```
❌ BAD:
"The best weight loss product!"

✅ GOOD:
"A weight loss product clinically studied to support healthy weight management."
```

### Pattern 3: Guarantees vs. Probabilities

```
❌ BAD:
"Guaranteed to work for everyone!"

✅ GOOD:
"May help support your goals. Results vary by individual."
```

### Pattern 4: Before/After Images

```
❌ BAD:
Before/after photos without disclaimer

✅ GOOD:
Before/after photos + prominent "Results may vary" disclaimer
+ individual results photos showing variety
```

---

## Workflow Example: Marketing Team

1. **Create Ad Copy** → Copy ready for review

2. **Submit for Compliance Check** → Use single ad checker

   ```
   Marketing Copy: [paste text]
   Platform: Meta/Facebook
   Category: Weight Loss
   Image: (optional)
   ```

3. **Review Report** → See compliance score and violations

4. **If FAIL or REVIEW:**

   - Read each violation
   - Apply suggested fixes
   - Resubmit for verification
   - Repeat until PASS

5. **If PASS:**

   - Copy is ready to publish
   - Can proceed to ad platform
   - Track performance

6. **Batch Check for Campaign:**

   - 5+ ad variants
   - Submit as batch
   - Get comparative scores
   - Choose best performers

7. **Analytics Review (Monthly):**
   - Check most common violations
   - Update team on best practices
   - Identify training needs

---

## Expected Violations by Category

### Weight Loss

- Missing "Results may vary"
- Missing "Consult your doctor"
- Claims like "lose X pounds guaranteed"
- Before/after without disclaimer

### ED

- Missing "Consult your doctor" (most common)
- Missing "Rx required"
- Missing disclaimers about drug interactions
- Overstated effectiveness claims

### Hair Loss

- Missing "Results may vary"
- Missing medical consultation disclaimer
- Claims like "cure baldness"
- Before/after without disclaimer

### Skin Care

- Missing "Results may vary"
- Claims like "cure acne"
- Missing dermatologist consultation note
- Medical claims without support

---

## Troubleshooting Common Issues

### Issue: "Score is lower than expected"

**Reason:** Platform strictness level affects scoring

- Meta: Strictness 10/10 (hardest)
- Facebook: Strictness 10/10 (hardest)
- Instagram: Strictness 9/10 (strict)
- Google Ads & TikTok: Strictness 8/10

**Solution:** Adjust language, add more disclaimers

### Issue: "False positive - 'cure' is in the brand name"

**Current:** Catches all instances
**Workaround:** Avoid terms that conflict with policies, or use quotes
**Future:** Will support exceptions list

### Issue: "Image analysis says before/after but image URL doesn't have before/after"

**Reason:** Mock implementation (ready for Vision API)
**Solution:** Integrate Claude Vision or GPT-4V for real analysis

### Issue: "Disclaimer found but still flagged as missing"

**Reason:** Case sensitivity or exact phrase matching
**Check:** Ensure exact text: "Consult your doctor" (not "consult a doctor")

---

## Performance Benchmarks

- Single ad check: 150-400ms
- Batch check (10 ads): 1.5-4s
- Analytics query: 50-150ms
- Database operations: <50ms

---

## Next Steps for Your Team

1. ✅ **Install & Test** - Run the application locally
2. ✅ **Review Examples** - Study the violation patterns
3. ✅ **Create Guidelines** - Train team on compliant copy
4. ✅ **Implement** - Add to ad review workflow
5. ✅ **Iterate** - Update policies as regulations change
6. ✅ **Integrate** - Connect to ad management platforms

---

**Ready to ensure compliant healthcare ads! 🏥**
