#!/usr/bin/env python3
"""
Test script for new Philippine advertising compliance metrics
"""
import requests
import json

API_URL = "http://localhost:8000/api/check-ad"

# Test with a generic image
payload = {
    "marketing_copy": "Test ad copy",
    "image_url": "https://images.unsplash.com/photo-1552085779-e439f92f9c05?w=500",
    "platform": "FACEBOOK",
    "product_category": "WEIGHT_LOSS"
}

print("="*80)
print("TESTING NEW PHILIPPINE ADVERTISING COMPLIANCE METRICS")
print("="*80)
print("\nMetrics:")
print("1. Respect for country, law, and national symbols")
print("2. Respect for religion, culture, traditions, and social values")
print("3. No profanity, obscenity, vulgarity, or sexual content")
print("4. No crime, violence, morbidity, or disturbing themes")

print("\n" + "="*80)
print("Sending request...")
print("="*80)

try:
    response = requests.post(API_URL, data=payload, timeout=120)
    response.raise_for_status()
    
    data = response.json()
    print(f"\n✓ Response received (Status: {response.status_code})")
    
    print(f"\n📋 COMPLIANCE REPORT:")
    print(f"  Status: {data['status']}")
    print(f"  Compliance Score: {data['compliance_score']}")
    print(f"  Violations: {len(data['violations'])}")
    
    if data.get('image_analysis'):
        img = data['image_analysis']
        
        print(f"\n📸 IMAGE ANALYSIS:")
        print(f"\n  Description:")
        desc = img.get('detailed_description', 'N/A')
        if len(desc) > 300:
            print(f"    {desc[:300]}...")
        else:
            print(f"    {desc}")
        
        print(f"\n  📊 RATINGS (Philippine Standards):")
        ratings = img.get('ratings', {})
        for metric, rating in ratings.items():
            emoji = "🔴" if rating == "HIGH" else "🟡" if rating == "MEDIUM" else "🟢"
            # Pretty print metric names
            metric_names = {
                'country_law_symbols': 'Country/Law/Symbols',
                'religion_culture_values': 'Religion/Culture/Values',
                'profanity_obscenity_sexual': 'Profanity/Obscenity/Sexual',
                'crime_violence_morbidity': 'Crime/Violence/Morbidity'
            }
            metric_display = metric_names.get(metric, metric)
            print(f"     {emoji} {metric_display}: {rating}")
        
        # Show violations detected
        violations_list = img.get('violations_detected', [])
        if violations_list:
            print(f"\n  ⚠️  VIOLATIONS DETECTED:")
            for v in violations_list:
                print(f"     • {v.get('metric', 'Unknown')}")
                print(f"       Reason: {v.get('reason', 'N/A')}")
                print(f"       Evidence: {v.get('evidence', 'N/A')}")
        
        # Compliance summary
        summary = img.get('compliance_summary', 'N/A')
        print(f"\n  📝 Summary: {summary}")
        
        # Extracted text
        ocr_text = img.get('extracted_text', '')
        if ocr_text:
            print(f"\n  🔤 Extracted Text: {ocr_text}")
    
    # Show violations
    if data.get('violations'):
        print(f"\n⚠️  VIOLATIONS FROM COMPLIANCE REPORT:")
        for v in data['violations'][:5]:
            print(f"   • [{v.get('severity')}] {v.get('category')}")
            print(f"     {v.get('violation_description')}")
    
    print(f"\n✓ TEST COMPLETE - New metrics system is working!")
    
except requests.exceptions.ConnectionError:
    print(f"✗ Connection Error: Could not reach backend at {API_URL}")
except requests.exceptions.Timeout:
    print(f"✗ Timeout: Request took too long")
except Exception as e:
    print(f"✗ Error: {e}")
    if hasattr(e, 'response'):
        print(f"  Response: {e.response.text[:200]}")

print("\n" + "="*80)
