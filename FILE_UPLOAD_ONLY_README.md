# FILE UPLOAD ONLY - QUICK START ✅

## Status: ✅ ENFORCED - URLs NO LONGER WORK

---

## The Rule

**ONLY file uploads accepted. Image links/URLs DO NOT WORK.**

### ❌ This DOESN'T Work Anymore

```
image_url=https://example.com/image.jpg
```

### ✅ This is the ONLY Way

```
Upload image file directly
```

---

## API Endpoints

### Single Image Check

```
POST /api/check-ad
```

**Required:**

- marketing_copy (text)
- platform (META, FACEBOOK, INSTAGRAM, GOOGLE_ADS, TIKTOK)
- product_category (ED, WEIGHT_LOSS, HAIR_LOSS, SKIN_CARE)
- image (FILE UPLOAD - REQUIRED)

### Batch Processing

```
POST /api/check-batch
```

**Required:**

- batch_name (text)
- files (MULTIPLE FILE UPLOADS - REQUIRED)

---

## Usage Examples

### cURL

```bash
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=Product description" \
  -F "platform=META" \
  -F "product_category=ED" \
  -F "image=@image.jpg"
```

### Python

```python
with open("image.jpg", "rb") as img:
    requests.post(
        "http://localhost:8000/api/check-ad",
        files={"image": img},
        data={
            "marketing_copy": "Description",
            "platform": "META",
            "product_category": "ED"
        }
    )
```

### JavaScript

```javascript
const formData = new FormData();
formData.append("marketing_copy", "Description");
formData.append("platform", "META");
formData.append("product_category", "ED");
formData.append("image", fileInput.files[0]);

fetch("/api/check-ad", { method: "POST", body: formData });
```

---

## Supported Formats

✓ JPG
✓ PNG
✓ GIF
✓ WebP

**Max Size:** 5MB per image

---

## Error Messages

| Error                         | Cause            | Fix                  |
| ----------------------------- | ---------------- | -------------------- |
| `Image file is REQUIRED`      | No file uploaded | Upload image file    |
| `exceeds maximum size of 5MB` | File too large   | Use smaller image    |
| `Unsupported image format`    | Wrong format     | Use JPG/PNG/GIF/WebP |

---

## Key Points

1. **FILE UPLOAD MANDATORY** - No optional parameter
2. **NO URL SUPPORT** - Links will not work
3. **VALIDATED** - File size, format, presence all checked
4. **FAST** - Direct base64 encoding, no external fetch
5. **RELIABLE** - Self-contained data, no URL dependency

---

**REMEMBER:** Upload files only. Links don't work!
