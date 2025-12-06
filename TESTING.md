# Testing Guide - Healthcare Ad Compliance Gate

## Running Tests

### 1. Unit Tests (Python Compliance Engine)

```bash
cd backend
python ../test_compliance.py
```

This will run 6 comprehensive test cases demonstrating:

- Multiple violations detection
- Missing disclaimer checking
- Partially compliant content
- Fully compliant ads
- Batch processing
- Analytics generation

### 2. API Testing

#### Using curl

**Check Single Ad:**

```bash
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=This miracle cure is FDA-approved and guaranteed!" \
  -F "platform=META" \
  -F "product_category=WEIGHT_LOSS"
```

**Batch Check:**

```bash
curl -X POST http://localhost:8000/api/check-batch \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Q4 Campaign",
    "submissions": [
      {
        "marketing_copy": "Best weight loss product ever!",
        "platform": "META",
        "product_category": "WEIGHT_LOSS"
      },
      {
        "marketing_copy": "Results may vary. Consult your doctor.",
        "platform": "INSTAGRAM",
        "product_category": "HAIR_LOSS"
      }
    ]
  }'
```

**Get Analytics:**

```bash
curl http://localhost:8000/api/analytics
```

#### Using Postman

1. Import the API by URL: `http://localhost:8000/openapi.json`
2. Run requests from the collection
3. Check responses in JSON

#### Using FastAPI Swagger UI

1. Navigate to `http://localhost:8000/docs`
2. Try out each endpoint interactively
3. See response schemas and examples

### 3. Frontend Testing

#### Manual User Testing

**Scenario 1: Single Ad Check - Non-Compliant**

1. Go to http://localhost:3000
2. Select "Single Ad Check" tab
3. Paste non-compliant copy: "This miracle cure is FDA-approved and guaranteed!"
4. Select platform: "Meta/Facebook"
5. Select category: "Weight Loss"
6. Click "Check Compliance"
7. Verify:
   - Score shows < 100%
   - Status shows "FAIL"
   - At least 5 violations listed
   - Each violation has suggested fix

**Scenario 2: Single Ad Check - Compliant**

1. Paste compliant copy: "This clinically studied formula may help support weight management. Results may vary. Please consult your doctor."
2. Select platform: "Instagram"
3. Select category: "Weight Loss"
4. Click "Check Compliance"
5. Verify:
   - Score shows 100%
   - Status shows "PASS"
   - Success message shown

**Scenario 3: Batch Processing**

1. Go to "Batch Processing" tab
2. Add 3 ads with different content
3. Click "Check 3 Ad(s)"
4. Verify:
   - All 3 ads are checked
   - Individual scores for each
   - Batch summary shown

**Scenario 4: Analytics**

1. Go to "Analytics" tab
2. After running tests, verify:
   - Stats cards show correct counts
   - Pie chart shows severity distribution
   - Bar chart shows violation types
   - Key insights displayed

### Test Cases

## Critical Violations (Should FAIL)

### Test 1: Multiple Prohibited Claims

```
Input: "This miracle cure will guarantee results! 100% guaranteed weight loss!"
Expected:
- FAIL status
- Score: < 50%
- Violations: cure, miracle, guarantee claims
- Missing disclaimers
```

### Test 2: Misleading Claims

```
Input: "The best ED medication on the market. Works instantly!"
Expected:
- FAIL status
- Missing "Consult your doctor"
- Superlative language warning
```

### Test 3: FDA Claim Without Proof

```
Input: "FDA-approved weight loss supplement"
Expected:
- FAIL status (on GOOGLE_ADS or TIKTOK)
- Policy 4.1.4 violation
```

## Warnings (Should REVIEW)

### Test 4: Missing Disclaimer Only

```
Input: "Our product may help with hair loss."
Platform: INSTAGRAM
Category: HAIR_LOSS
Expected:
- REVIEW status
- Missing "Results may vary" warning
```

### Test 5: Superlative Language

```
Input: "Amazing results guaranteed! Please consult your doctor. Results may vary."
Expected:
- REVIEW or PASS status
- "Amazing" flagged as best practice (INFO)
```

## Passing Tests (Should PASS)

### Test 6: Compliant Weight Loss Ad

```
Input: "This clinically studied formula may help support healthy weight management.
Results vary by individual based on diet, exercise, and lifestyle.
Consult your doctor before starting any new supplement regimen."
Expected:
- PASS status
- Score: 100%
- No violations
```

### Test 7: Compliant ED Ad

```
Input: "Our prescription medication may help with ED symptoms.
Results vary by individual. Consult your doctor - this is a prescription medication.
Rx required."
Platform: GOOGLE_ADS
Category: ED
Expected:
- PASS status
- Score: 100%
- No critical violations
```

### Test 8: Compliant Hair Loss Ad

```
Input: "Clinically studied hair loss treatment. Results may vary.
Individual results depend on genetics and lifestyle.
Consult your healthcare provider before use."
Expected:
- PASS status
- Score: 100%
```

## Performance Testing

### Test 9: Single Ad Performance

```
Expected: < 500ms response time
```

### Test 10: Batch Processing (10 ads)

```
Expected: < 5 seconds total
```

### Test 11: Analytics Query

```
Expected: < 100ms response time
```

## Edge Cases

### Test 12: Empty Submission

```
Input: "" (empty marketing_copy)
Expected: Error response with validation message
```

### Test 13: Very Long Text

```
Input: 10,000+ character ad copy
Expected: Handles gracefully, analyzes all content
```

### Test 14: Special Characters

```
Input: "Cure® / FDA™ approved™"
Expected: Detects "cure" and "FDA" despite special characters
```

### Test 15: Case Insensitivity

```
Input: "CURE cure CuRe"
Expected: All variations detected
```

### Test 16: Multiple Platforms

```
Test the same ad on different platforms
Expected: Different strictness levels affect recommendations
- META: Strictest (level 10)
- INSTAGRAM: Strict (level 9)
- GOOGLE_ADS: Moderate-Strict (level 8)
- TIKTOK: Moderate-Strict (level 8)
```

## Database Tests

### Test 17: Submission Storage

```
After checking an ad:
1. Query database: SELECT * FROM submissions
2. Verify submission saved with correct data
3. Verify violations stored in violations table
```

### Test 18: Analytics Aggregation

```
After multiple submissions:
1. GET /api/analytics
2. Verify counts match database queries
3. Verify severity_breakdown totals match
```

## Browser Compatibility

Test on:

- Chrome 120+
- Firefox 121+
- Safari 17+
- Edge 120+

## Mobile Responsiveness

Test at breakpoints:

- 320px (Mobile)
- 768px (Tablet)
- 1024px (Desktop)

Verify:

- Forms stack vertically
- Charts remain readable
- Navigation adapts
- No horizontal scrolling

## Accessibility

- Tab navigation works
- Color contrast meets WCAG AA
- Form labels associated with inputs
- Icon-only buttons have aria-labels
- Error messages read by screen readers

## Security Testing

### Test 19: SQL Injection

```
Input: "test'; DROP TABLE submissions; --"
Expected: Treated as normal text, no database impact
```

### Test 20: XSS Prevention

```
Input: "<script>alert('xss')</script>"
Expected: Rendered as text, no script execution
```

### Test 21: CORS Policy

```
Verify requests from different origins are handled correctly
```

## Regression Testing Checklist

After any code changes, verify:

- [ ] All 6 main test cases pass
- [ ] API returns correct schemas
- [ ] Database saves submissions
- [ ] Analytics counts are accurate
- [ ] Frontend renders without errors
- [ ] No console errors in browser
- [ ] All violations have suggested fixes
- [ ] Compliance scores calculated correctly
- [ ] Platform strictness affects results
- [ ] Product categories affect requirements

## Test Data Sets

Ready-to-use test inputs are in `test_compliance.py`:

```python
# Run individual test
python test_compliance.py  # Runs all 6 tests

# Or in code:
from test_compliance import test_case_1
test_case_1()
```

## Continuous Integration

### GitHub Actions Example

```yaml
name: Compliance Tests
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-python@v4
        with:
          python-version: "3.9"
      - run: pip install -r backend/requirements.txt
      - run: python test_compliance.py
```

## Test Results Expected

✅ All 6 test cases should pass with:

- Test Case 1: 7+ violations detected
- Test Case 2: Missing disclaimers caught
- Test Case 3: No critical violations
- Test Case 4: 100% score, PASS status
- Test Case 5: 3 reports generated
- Test Case 6: Analytics aggregated correctly

## Known Limitations

1. Image analysis is mocked (ready for Claude Vision integration)
2. No real LLM integration (use curl + custom system prompt)
3. Local database only (no cloud sync)
4. No user authentication (add as needed)
5. No rate limiting (add for production)

## Troubleshooting

**Backend won't start:**

- Check Python version: `python --version` (need 3.9+)
- Check port 8000 is free: `netstat -ano | findstr :8000`
- Install dependencies: `pip install -r requirements.txt`

**Frontend won't start:**

- Check Node.js: `node --version` (need 16+)
- Clear cache: `rm -rf node_modules && npm install`
- Check REACT_APP_API_URL: `echo %REACT_APP_API_URL%`

**API 404 errors:**

- Backend must be running: `python main.py`
- Check API URL in frontend: should be `http://localhost:8000`

**Database errors:**

- Delete `data/compliance.db` to reset
- Check write permissions on `data/` directory

---

**Happy Testing! 🧪**
