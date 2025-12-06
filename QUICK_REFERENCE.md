# Quick Reference - Healthcare Ad Compliance Gate

## Installation (5 minutes)

```bash
# Backend
cd backend
pip install -r requirements.txt
python main.py

# Frontend (new terminal)
cd frontend
npm install
REACT_APP_API_URL=http://localhost:8000 npm start
```

## Access Points

| Service      | URL                        | Purpose                |
| ------------ | -------------------------- | ---------------------- |
| **Frontend** | http://localhost:3000      | User interface         |
| **API**      | http://localhost:8000      | REST endpoints         |
| **API Docs** | http://localhost:8000/docs | Interactive Swagger UI |
| **Database** | data/compliance.db         | SQLite database        |

---

## API Endpoints

### Check Single Ad

```
POST /api/check-ad
Content-Type: multipart/form-data

marketing_copy=<text>
platform=<META|FACEBOOK|INSTAGRAM|GOOGLE_ADS|TIKTOK>
product_category=<ED|WEIGHT_LOSS|HAIR_LOSS|SKIN_CARE>
image_url=<optional URL>

Response: ComplianceReport (JSON)
```

### Batch Check

```
POST /api/check-batch
Content-Type: application/json

{
  "name": "Batch Name",
  "submissions": [ ... ]
}

Response: { batch_name, total, reports: [...] }
```

### Get Analytics

```
GET /api/analytics
Response: { total_submissions, severity_breakdown, most_common_violations }
```

### Get Policies

```
GET /api/policies
Response: Complete policy database
```

---

## Key Violations

| Violation                    | Severity | Platform      | Fix                      |
| ---------------------------- | -------- | ------------- | ------------------------ |
| "cure" claim                 | CRITICAL | All           | "may help with symptoms" |
| "miracle" claim              | CRITICAL | All           | "effective solution"     |
| "guaranteed"                 | CRITICAL | All           | "may help"               |
| Missing "Consult doctor"     | CRITICAL | All           | Add to copy              |
| Missing "Results vary"       | CRITICAL | All           | Add to copy              |
| FDA-approved (no proof)      | CRITICAL | Google/TikTok | "Clinically studied"     |
| Before/after (no disclaimer) | WARNING  | Meta/IG       | Add "Results vary"       |
| Superlative language         | INFO     | All           | Use comparative terms    |

---

## Compliance Scoring

| Score      | Status    | Action              |
| ---------- | --------- | ------------------- |
| **100%**   | ✅ PASS   | Ready to publish    |
| **50-99%** | ⚠️ REVIEW | Address warnings    |
| **0-49%**  | ❌ FAIL   | Fix critical issues |

---

## Platform Strictness

| Platform   | Level | Notes                         |
| ---------- | ----- | ----------------------------- |
| Meta       | 10/10 | Strictest healthcare policies |
| Facebook   | 10/10 | Same as Meta                  |
| Instagram  | 9/10  | Strict visual scrutiny        |
| Google Ads | 8/10  | Requires FDA compliance       |
| TikTok     | 8/10  | Age-gating required           |

---

## Product Requirements

### Weight Loss

- ✅ "Results may vary"
- ✅ "Consult your doctor"
- ❌ "Lose X pounds guaranteed"

### Erectile Dysfunction

- ✅ "Results may vary"
- ✅ "Consult your doctor"
- ✅ "Rx required"
- ❌ Claims of instantaneous results

### Hair Loss

- ✅ "Results may vary"
- ✅ "Consult your doctor"
- ❌ "Cure baldness"

### Skin Care

- ✅ "Results may vary"
- ⚠️ Medical consultation note
- ❌ "Cure acne"

---

## Common Patterns

### ❌ Non-Compliant

```
"This miracle cure will guarantee results! FDA-approved!"
"Lose 30 pounds in 30 days or your money back!"
"The best weight loss product on the market!"
```

### ✅ Compliant

```
"May help support weight management. Results vary by individual.
Consult your doctor. Individual results vary."

"Clinically studied formula. Results may vary.
Consult your healthcare provider."
```

---

## File Structure

```
HealthcareAd/
├── backend/
│   ├── main.py              # FastAPI server
│   ├── models.py            # Pydantic schemas
│   ├── compliance_engine.py # Core logic
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── components/
│   ├── public/
│   └── package.json
├── data/
│   ├── policies.json        # Policy rules
│   └── compliance.db        # SQLite (created at runtime)
├── README.md
├── TESTING.md
├── EXAMPLES.md
├── DEPLOYMENT.md
└── test_compliance.py
```

---

## Database Schema

**submissions table**

- id (PRIMARY KEY)
- data (JSON)
- timestamp

**violations table**

- id (PRIMARY KEY)
- submission_id (FOREIGN KEY)
- violation_type
- severity
- timestamp

---

## Testing

```bash
# Run compliance engine tests
python test_compliance.py

# This runs 6 test cases with real violations
```

## Docker

```bash
# Build and run with Docker Compose
docker-compose build
docker-compose up

# Access at http://localhost
```

---

## Troubleshooting

| Issue                | Solution                          |
| -------------------- | --------------------------------- |
| Backend won't start  | Check Python 3.9+, port 8000 free |
| Frontend won't start | Check Node.js 16+, npm installed  |
| API 404              | Backend must be running on 8000   |
| Database locked      | Restart application               |
| CORS errors          | Check REACT_APP_API_URL           |

---

## Example Requests

### curl - Check Ad

```bash
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=This product works!" \
  -F "platform=META" \
  -F "product_category=WEIGHT_LOSS"
```

### Python - Check Ad

```python
from compliance_engine import ComplianceGate
from models import AdSubmission, Platform, ProductCategory

gate = ComplianceGate()
submission = AdSubmission(
    marketing_copy="Your ad copy here",
    platform=Platform.META,
    product_category=ProductCategory.WEIGHT_LOSS
)
report = gate.check_submission(submission)
print(report.compliance_score)
```

### JavaScript - Check Ad

```javascript
const formData = new FormData();
formData.append("marketing_copy", "Your ad copy");
formData.append("platform", "META");
formData.append("product_category", "WEIGHT_LOSS");

fetch("http://localhost:8000/api/check-ad", {
  method: "POST",
  body: formData,
})
  .then((r) => r.json())
  .then((report) => console.log(report.compliance_score));
```

---

## Features Checklist

- ✅ Single ad compliance checking
- ✅ Batch processing (multiple ads)
- ✅ Text analysis with regex patterns
- ✅ Image analysis (mock - ready for Claude Vision)
- ✅ Compliance scoring (0-100%)
- ✅ Violation categorization
- ✅ Suggested fixes for each violation
- ✅ Platform-specific rules (5 platforms)
- ✅ Product categories (4 types)
- ✅ Policy database (JSON + SQLite)
- ✅ Analytics dashboard
- ✅ Batch history tracking
- ✅ React UI with visualization
- ✅ REST API with Swagger docs
- ✅ Docker support
- ✅ Comprehensive testing

---

## Policy References

**Policy 4.x** - Prohibited Claims

- 4.1.1: "cure" claims
- 4.1.2: "miracle" claims
- 4.1.3: "guaranteed results"
- 4.1.4: FDA claims without proof

**Policy 5.x** - Required Disclaimers

- 5.1.1: Medical consultation
- 5.1.2: Rx requirement
- 5.1.3: Results may vary

**Policy 6.x** - Image Issues

- 6.1.1: Before/after without disclaimer
- 6.1.2: Negative body imagery
- 6.1.3: Nudity/sensitive content

**Policy 7.x** - Platform Rules

- 7.1.1: Meta strictness
- 7.1.2: Google FDA compliance
- 7.1.3: TikTok age-gating

**Policy 8.x** - Best Practices

- 8.1.1: Comparative vs superlative language
- 8.1.2: Scientific evidence
- 8.1.3: Ingredient transparency

---

## Next Steps

1. ✅ Run setup.bat (or setup.sh for Mac/Linux)
2. ✅ Start services with start_services.bat
3. ✅ Open http://localhost:3000
4. ✅ Test with examples from EXAMPLES.md
5. ✅ Review TESTING.md for comprehensive tests
6. ✅ Check DEPLOYMENT.md for production setup

---

## Support

- **Docs**: README.md, TESTING.md, EXAMPLES.md, DEPLOYMENT.md
- **Test**: test_compliance.py
- **API Docs**: http://localhost:8000/docs
- **Code**: Well-commented in backend/compliance_engine.py

---

**Version**: 1.0  
**Last Updated**: December 2025  
**Status**: Production Ready ✅
