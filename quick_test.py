#!/usr/bin/env python3
"""Quick test of the image rating system"""

import requests
import json
import time

# Wait for backend to be ready
time.sleep(2)

API_URL = "http://localhost:8000/api/check-ad"

payload = {
    "marketing_copy": "Lose 30 pounds in 30 days!",
    "image_url": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=500",
    "platform": "FACEBOOK",
    "product_category": "WEIGHT_LOSS"
}

print("=" * 80)
print("TESTING IMAGE RATING SYSTEM")
print("=" * 80)
print(f"\nRequest payload (form data):")
print(json.dumps(payload, indent=2))

try:
    print(f"\nSending request to {API_URL}...")
    response = requests.post(API_URL, data=payload, timeout=60)
    response.raise_for_status()
    
    print(f"✓ Response received (Status: {response.status_code})")
    
    data = response.json()
    
    print(f"\n✓ COMPLIANCE REPORT:")
    print(f"  Status: {data['status']}")
    print(f"  Compliance Score: {data['compliance_score']}")
    print(f"  Violations: {len(data.get('violations', []))}")
    
    if 'image_analysis' in data and data['image_analysis']:
        print(f"\n✓ IMAGE ANALYSIS:")
        img = data['image_analysis']
        
        print(f"  Description: {img.get('description', 'N/A')[:80]}...")
        print(f"  Is Compliant: {img.get('is_compliant', 'N/A')}")
        print(f"  From Cache: {img.get('from_cache', False)}")
        
        ratings = img.get('ratings', {})
        print(f"\n  RATINGS:")
        for metric, rating in ratings.items():
            emoji = "🟢" if rating == "LOW" else "🟡" if rating == "MEDIUM" else "🔴"
            print(f"    {emoji} {metric}: {rating}")
        
        if img.get('extracted_text'):
            print(f"\n  OCR Text: {img['extracted_text']}")
        
        print(f"\n  Summary: {img.get('summary', 'N/A')[:100]}...")
        
        print("\n✓ TEST PASSED - Rating system is working!")
    else:
        print("\n✗ No image_analysis in response")
        print(f"Full response: {json.dumps(data, indent=2)[:500]}")

except Exception as e:
    print(f"\n✗ Error: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 80)
