# 🧪 Testing File Upload System

## Quick Test Steps

### 1. Start Backend

```bash
cd c:\Users\Mark\Documents\HealthcareAd\backend
python main.py
```

Expected output:

```
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### 2. Start Frontend

```bash
cd c:\Users\Mark\Documents\HealthcareAd\frontend
npm start
```

Expected output:

```
Compiled successfully!
Listening on port 3000
```

### 3. Open Browser

```
http://localhost:3000
```

### 4. Test Form

#### Test 1: No Image Selected

1. Enter marketing copy: "Test product"
2. Select platform: META
3. Select category: ED
4. Click "Check Compliance" WITHOUT selecting image
5. Expected: Alert "Please upload an image file"

#### Test 2: Select Image

1. Click "Choose File" button
2. Select any JPG/PNG/GIF/WebP image from computer
3. Expected: Image preview appears with filename and size

#### Test 3: File Type Validation

1. Try to select a .txt file or .pdf
2. Expected: Alert "Please upload a valid image file (JPG, PNG, GIF, or WebP)"
3. Try to select a .bmp or other format
4. Expected: File not accepted / alert message

#### Test 4: File Size Validation

1. Try to select a file larger than 5MB
2. Expected: Alert "Image file must be smaller than 5MB"

#### Test 5: Valid Submission

1. Enter marketing copy: "Amazing weight loss pills - guaranteed results!"
2. Select platform: META
3. Select category: WEIGHT_LOSS
4. Select valid image (< 5MB, JPG/PNG/GIF/WebP)
5. Click "Check Compliance"
6. Expected: Compliance report displays with violations

#### Test 6: Verify Image Analysis

1. Look for "Image Analysis" section in report
2. Check that ratings appear (LOW/MEDIUM/HIGH)
3. Check that image description appears
4. Expected: Image was analyzed (not just text)

---

## API Testing (cURL)

### Single Image Upload

```bash
curl -X POST http://localhost:8000/api/check-ad \
  -F "marketing_copy=Test ad" \
  -F "platform=META" \
  -F "product_category=WEIGHT_LOSS" \
  -F "image=@C:\path\to\image.jpg"
```

Expected: ComplianceReport JSON

### Batch Upload

```bash
curl -X POST http://localhost:8000/api/check-batch \
  -F "batch_name=Test" \
  -F "files=@C:\path\to\image1.jpg" \
  -F "files=@C:\path\to\image2.jpg"
```

Expected: Batch results with multiple reports

---

## Verification Checklist

### Frontend

- [ ] Form loads without errors
- [ ] File input visible (not text input for URL)
- [ ] Can select image file
- [ ] Preview appears after selection
- [ ] Cannot submit without image
- [ ] File validation works
- [ ] Size validation works

### Backend

- [ ] Accepts file upload on /api/check-ad
- [ ] Rejects missing image file (400 error)
- [ ] Rejects large files > 5MB (413 error)
- [ ] Rejects invalid formats (415 error)
- [ ] Analyzes uploaded image
- [ ] Returns compliance report

### Integration

- [ ] Frontend successfully submits to backend
- [ ] Image data received correctly
- [ ] Compliance report displays in UI
- [ ] Image analysis appears in report
- [ ] Ratings shown (LOW/MEDIUM/HIGH)

---

## Example Test Image

Create a simple test image:

```python
from PIL import Image

# Create 300x200 red image
img = Image.new('RGB', (300, 200), color='red')
img.save('test_image.jpg')
```

Then upload this in the form.

---

## Common Issues

### "Cannot find module" error

```
Solution: npm install in frontend directory
```

### Backend won't start

```
Solution: Check Python path, install requirements
python -m pip install -r backend/requirements.txt
```

### Frontend won't start

```
Solution: Check Node version, reinstall dependencies
npm install
```

### Image won't upload

```
Check: File is actually selected
Check: File size < 5MB
Check: File is JPG/PNG/GIF/WebP
Check: Network tab in DevTools shows error
```

### Form says "Image is required" but file selected

```
Check: File was fully loaded
Check: Browser console for errors
Try: Refresh page and try again
```

---

## Success Indicators

✅ File upload input shows in form (not URL text input)
✅ Can select and preview image
✅ Form won't submit without image
✅ Backend receives image file
✅ Compliance report includes image analysis
✅ Image ratings appear in report
✅ No errors in browser console
✅ No errors in backend logs

---

## Next Steps After Testing

1. If all tests pass → Ready for production
2. If tests fail → Check error messages and logs
3. File upload not working → Check CORS settings
4. Image not analyzed → Check OpenAI API key
5. Slow responses → May need larger images

---

**Test Duration:** ~5-10 minutes
**Expected Outcome:** ✅ All tests pass
**Then Deploy:** To production
