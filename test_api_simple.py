import requests
import json

# Simple test without importing backend modules
url = "http://localhost:8000/api/check"

payload = {
    "id": "test_vision_fix",
    "marketing_copy": "Experience the difference with our premium product.",
    "image_url": "https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400",
    "platform": "facebook",
    "product_category": "GENERAL"
}

try:
    print("Making API request...")
    response = requests.post(url, json=payload, timeout=35)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("\n✅ SUCCESS - Vision API Call Completed")
        print(f"\nCompliance Status: {data.get('status')}")
        print(f"Compliance Score: {data.get('compliance_score')}/100")
        
        img_analysis = data.get('image_analysis', {})
        if img_analysis:
            print(f"\n📊 Image Analysis:")
            desc = img_analysis.get('detailed_description', '')
            if desc:
                print(f"  ✓ Description: {len(desc.split())} words")
            else:
                print(f"  ❌ No description")
            
            ratings = img_analysis.get('ratings', {})
            if ratings:
                print(f"\n  Ratings:")
                for m, r in ratings.items():
                    emoji = "🟢" if r == "LOW" else "🟡" if r == "MEDIUM" else "🔴"
                    print(f"    {emoji} {m}: {r}")
    else:
        print(f"Error {response.status_code}")
        print(response.text[:500])
        
except requests.exceptions.Timeout:
    print("❌ TIMEOUT - API took too long (might be quota limit)")
except Exception as e:
    print(f"❌ ERROR: {e}")
