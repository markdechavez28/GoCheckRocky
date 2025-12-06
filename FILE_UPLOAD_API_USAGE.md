# File Upload API Usage Guide

## API Endpoint

**POST** `/api/check-ad`

---

## Request Format

### Content-Type

```
multipart/form-data
```

### Parameters

| Parameter          | Type   | Required | Description                                                              |
| ------------------ | ------ | -------- | ------------------------------------------------------------------------ |
| `marketing_copy`   | string | Yes      | The ad text to check                                                     |
| `platform`         | string | Yes      | Target platform: `META`, `FACEBOOK`, `INSTAGRAM`, `GOOGLE_ADS`, `TIKTOK` |
| `product_category` | string | Yes      | Product category: `ED`, `WEIGHT_LOSS`, `HAIR_LOSS`, `SKIN_CARE`          |
| `image`            | file   | No       | Image file to analyze (JPG, PNG, GIF, WebP)                              |

---

## Request Examples

### cURL

```bash
# Basic file upload
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=Guaranteed results in 7 days!" \
  -F "platform=META" \
  -F "product_category=ED" \
  -F "image=@/path/to/image.jpg"

# With verbose output
curl -v -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=Promotes sexual enhancement" \
  -F "platform=GOOGLE_ADS" \
  -F "product_category=ED" \
  -F "image=@/path/to/product.png"
```

### Python (requests)

```python
import requests

# Method 1: Simple file upload
with open("product.jpg", "rb") as img:
    response = requests.post(
        "http://localhost:8000/api/check-ad",
        files={"image": img},
        data={
            "marketing_copy": "Amazing healthcare product",
            "platform": "META",
            "product_category": "WEIGHT_LOSS"
        }
    )
    report = response.json()
    print(f"Compliant: {report['is_compliant']}")
    print(f"Violations: {len(report['violations'])}")

# Method 2: With error handling
try:
    files = {"image": open("image.jpg", "rb")}
    data = {
        "marketing_copy": "New formula, better results",
        "platform": "INSTAGRAM",
        "product_category": "HAIR_LOSS"
    }
    response = requests.post(
        "http://localhost:8000/api/check-ad",
        files=files,
        data=data
    )
    response.raise_for_status()
    report = response.json()

    # Process image analysis
    if report.get("image_analysis"):
        img_analysis = report["image_analysis"]
        print(f"Description: {img_analysis['detailed_description']}")
        print(f"Ratings: {img_analysis['ratings']}")

except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
finally:
    files["image"].close()

# Method 3: With multiple images (batch)
images = ["image1.jpg", "image2.png", "image3.jpg"]
for img_path in images:
    with open(img_path, "rb") as img:
        response = requests.post(
            "http://localhost:8000/api/check-ad",
            files={"image": img},
            data={
                "marketing_copy": "Same marketing copy",
                "platform": "META",
                "product_category": "ED"
            }
        )
        result = response.json()
        print(f"{img_path}: {result['is_compliant']}")
```

### JavaScript (fetch)

```javascript
// Method 1: File input element
const submitForm = async (event) => {
  event.preventDefault();

  const formData = new FormData();
  formData.append("marketing_copy", document.getElementById("copy").value);
  formData.append("platform", document.getElementById("platform").value);
  formData.append(
    "product_category",
    document.getElementById("category").value
  );
  formData.append("image", document.getElementById("imageInput").files[0]);

  try {
    const response = await fetch("/api/check-ad", {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const report = await response.json();
    displayReport(report);
  } catch (error) {
    console.error("Error:", error);
  }
};

// Method 2: Programmatic submission
async function checkAd(copy, platform, category, imageFile) {
  const formData = new FormData();
  formData.append("marketing_copy", copy);
  formData.append("platform", platform);
  formData.append("product_category", category);
  if (imageFile) {
    formData.append("image", imageFile);
  }

  return fetch("/api/check-ad", {
    method: "POST",
    body: formData,
  }).then((r) => r.json());
}

// Usage
const imageFile = document.getElementById("fileInput").files[0];
checkAd("Check this ad", "META", "ED", imageFile).then((report) => {
  console.log("Report:", report);
  console.log("Image Ratings:", report.image_analysis?.ratings);
});

// Method 3: With progress tracking
async function checkAdWithProgress(copy, platform, category, imageFile) {
  const formData = new FormData();
  formData.append("marketing_copy", copy);
  formData.append("platform", platform);
  formData.append("product_category", category);
  formData.append("image", imageFile);

  const xhr = new XMLHttpRequest();

  // Upload progress
  xhr.upload.addEventListener("progress", (e) => {
    if (e.lengthComputable) {
      const percentComplete = (e.loaded / e.total) * 100;
      console.log(`Upload: ${percentComplete.toFixed(0)}%`);
    }
  });

  // Completion
  xhr.addEventListener("load", () => {
    if (xhr.status === 200) {
      const report = JSON.parse(xhr.responseText);
      console.log("Report:", report);
    }
  });

  xhr.addEventListener("error", () => {
    console.error("Request failed");
  });

  xhr.open("POST", "/api/check-ad", true);
  xhr.send(formData);
}
```

### HTML Form

```html
<form id="complianceForm" enctype="multipart/form-data">
  <div>
    <label for="copy">Marketing Copy:</label>
    <textarea id="copy" name="marketing_copy" required></textarea>
  </div>

  <div>
    <label for="platform">Platform:</label>
    <select id="platform" name="platform" required>
      <option value="META">Meta (Facebook/Instagram)</option>
      <option value="GOOGLE_ADS">Google Ads</option>
      <option value="TIKTOK">TikTok</option>
    </select>
  </div>

  <div>
    <label for="category">Product Category:</label>
    <select id="category" name="product_category" required>
      <option value="ED">Erectile Dysfunction</option>
      <option value="WEIGHT_LOSS">Weight Loss</option>
      <option value="HAIR_LOSS">Hair Loss</option>
      <option value="SKIN_CARE">Skin Care</option>
    </select>
  </div>

  <div>
    <label for="image">Image:</label>
    <input
      type="file"
      id="image"
      name="image"
      accept="image/jpeg,image/png,image/gif,image/webp"
    />
    <img id="preview" style="max-width: 300px; display: none;" />
  </div>

  <button type="submit">Check Compliance</button>
</form>

<script>
  // File preview
  document.getElementById("image").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        document.getElementById("preview").src = event.target.result;
        document.getElementById("preview").style.display = "block";
      };
      reader.readAsDataURL(file);
    }
  });

  // Form submission
  document
    .getElementById("complianceForm")
    .addEventListener("submit", async (e) => {
      e.preventDefault();

      const formData = new FormData(e.target);

      try {
        const response = await fetch("/api/check-ad", {
          method: "POST",
          body: formData,
        });

        const report = await response.json();

        if (report.is_compliant) {
          alert("✓ Ad is compliant!");
        } else {
          alert(`✗ Found ${report.violations.length} violations`);
          console.log("Violations:", report.violations);
        }

        if (report.image_analysis) {
          console.log("Image Analysis:", report.image_analysis);
        }
      } catch (error) {
        alert("Error: " + error.message);
      }
    });
</script>
```

---

## Response Format

### Success (200 OK)

```json
{
  "id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
  "submission_timestamp": "2024-01-15T10:30:45.123456",
  "is_compliant": false,
  "summary": "Ad contains 2 violations",
  "compliance_score": 65,
  "violations": [
    {
      "id": "text_123",
      "severity": "CRITICAL",
      "category": "Text - Unsubstantiated Claims",
      "policy_reference": "Policy 3.1 - Substantiation",
      "violation_description": "Makes unsubstantiated medical claims",
      "suggested_fix": "Add clinical evidence supporting the claim",
      "confidence": 0.95
    },
    {
      "id": "image_456",
      "severity": "WARNING",
      "category": "Image - Suggestive Content",
      "policy_reference": "Policy 7.3 - Sexual Content",
      "violation_description": "Image contains potentially suggestive content",
      "suggested_fix": "Use less suggestive imagery",
      "confidence": 0.75
    }
  ],
  "image_analysis": {
    "detailed_description": "The image shows a male model in athletic wear with text overlay advertising sexual enhancement. The model is in a flexing pose.",
    "ratings": {
      "country_law_symbols": "LOW",
      "religion_culture_values": "LOW",
      "profanity_obscenity_sexual": "MEDIUM",
      "crime_violence_morbidity": "LOW"
    },
    "extracted_text": "AMAZING NEW FORMULA\nFREE TRIAL\nOR BETTER",
    "summary": "Image contains potentially suggestive marketing content",
    "is_compliant": false,
    "from_cache": false
  }
}
```

### Error (400 Bad Request)

```json
{
  "detail": "Invalid image format. Supported formats: JPG, PNG, GIF, WebP"
}
```

### Error (413 Payload Too Large)

```json
{
  "detail": "File size exceeds maximum allowed (5MB)"
}
```

---

## Response Fields

### Top Level

| Field                  | Type                | Description                       |
| ---------------------- | ------------------- | --------------------------------- |
| `id`                   | string              | Unique submission ID              |
| `submission_timestamp` | string              | ISO 8601 timestamp                |
| `is_compliant`         | boolean             | True if no violations found       |
| `summary`              | string              | Summary of compliance status      |
| `compliance_score`     | integer             | 0-100 score (100=fully compliant) |
| `violations`           | Violation[]         | List of violations found          |
| `image_analysis`       | ImageAnalysisReport | Image analysis results            |

### Violation Object

| Field                   | Type   | Description                   |
| ----------------------- | ------ | ----------------------------- |
| `id`                    | string | Unique violation ID           |
| `severity`              | string | `CRITICAL`, `WARNING`, `INFO` |
| `category`              | string | Violation category            |
| `policy_reference`      | string | Related policy reference      |
| `violation_description` | string | Detailed description          |
| `suggested_fix`         | string | Recommendations to fix        |
| `confidence`            | number | 0-1 confidence score          |

### ImageAnalysisReport Object

| Field                                | Type    | Description                    |
| ------------------------------------ | ------- | ------------------------------ |
| `detailed_description`               | string  | 200+ word description of image |
| `ratings`                            | object  | Compliance ratings by metric   |
| `ratings.country_law_symbols`        | string  | `LOW`, `MEDIUM`, or `HIGH`     |
| `ratings.religion_culture_values`    | string  | `LOW`, `MEDIUM`, or `HIGH`     |
| `ratings.profanity_obscenity_sexual` | string  | `LOW`, `MEDIUM`, or `HIGH`     |
| `ratings.crime_violence_morbidity`   | string  | `LOW`, `MEDIUM`, or `HIGH`     |
| `extracted_text`                     | string  | Text visible in image          |
| `summary`                            | string  | Summary of image compliance    |
| `is_compliant`                       | boolean | True if image is compliant     |
| `from_cache`                         | boolean | True if result from cache      |

---

## File Size Limits

| Type           | Limit             |
| -------------- | ----------------- |
| Image file     | 5 MB              |
| Marketing copy | 10,000 characters |
| Total request  | 10 MB             |

---

## Supported Platforms

- `META` - Meta (Facebook/Instagram/Messenger)
- `FACEBOOK` - Legacy Facebook only
- `INSTAGRAM` - Legacy Instagram only
- `GOOGLE_ADS` - Google Ads platform
- `TIKTOK` - TikTok platform

---

## Supported Product Categories

- `ED` - Erectile Dysfunction
- `WEIGHT_LOSS` - Weight Loss Products
- `HAIR_LOSS` - Hair Loss Products
- `SKIN_CARE` - Skin Care Products

---

## Common Errors

### Missing Required Field

```
Status: 400
{
  "detail": "marketing_copy is required"
}
```

### Invalid Image Format

```
Status: 400
{
  "detail": "Invalid image format. Supported: JPG, PNG, GIF, WebP"
}
```

### File Too Large

```
Status: 413
{
  "detail": "File size exceeds maximum (5MB)"
}
```

### Invalid Platform

```
Status: 400
{
  "detail": "Invalid platform. Must be: META, FACEBOOK, INSTAGRAM, GOOGLE_ADS, or TIKTOK"
}
```

### Invalid Category

```
Status: 400
{
  "detail": "Invalid category. Must be: ED, WEIGHT_LOSS, HAIR_LOSS, or SKIN_CARE"
}
```

---

## Rate Limiting

- **Requests per minute:** 60
- **Requests per hour:** 1,000
- **Concurrent requests:** 10

---

## Best Practices

1. **Always provide both text and image** for best compliance checking
2. **Use high-quality images** (at least 400x300 pixels)
3. **Include relevant context** in marketing copy
4. **Handle errors gracefully** and show user-friendly messages
5. **Cache results** when appropriate (don't re-submit identical content)
6. **Validate file size** before upload
7. **Show image preview** to user before submission

---

## Troubleshooting

### Image not analyzed

- **Check:** Image file is being uploaded (not just URL)
- **Check:** File format is JPG, PNG, GIF, or WebP
- **Check:** File size is under 5MB

### Always getting same rating

- **Check:** Image data is being sent to server (check Network tab)
- **Check:** Base64 encoding is working
- **Check:** MIME type is detected correctly

### Upload fails

- **Check:** File permissions are correct
- **Check:** Server disk space available
- **Check:** Request timeout is sufficient (>30 seconds for large files)

---

## Performance Tips

- Compress images before upload (quality > size)
- Use PNG for screenshots, JPG for photos
- Send requests in series (not parallel) to avoid rate limits
- Cache successful responses locally
- Show progress indicator for large uploads

---

**API Status:** ✅ Ready for Production
**Last Updated:** Today
**Version:** 1.0.0
