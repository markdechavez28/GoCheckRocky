#!/usr/bin/env python3
"""
Test script for the new image compliance rating system.
Tests the ImageAnalysisReport structure and rating metrics.
"""

import requests
import json
from datetime import datetime

# Backend API endpoint
API_URL = "http://localhost:8000/api/check-ad"

# Test cases with different image types
test_cases = [
    {
        "name": "Weight Loss Before/After",
        "marketing_copy": "Lose 30 pounds in 30 days! See amazing results!",
        "image_url": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=500",
        "platform": "FACEBOOK",
        "product_category": "WEIGHT_LOSS",
        "expected_ratings": {
            "before_after_comparison": "HIGH",
            "negative_body_imagery": "LOW",
            "nudity_sensitivity": "LOW"
        }
    },
    {
        "name": "Fitness/Wellness",
        "marketing_copy": "Transform your health with our fitness program",
        "image_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=500",
        "platform": "INSTAGRAM",
        "product_category": "FITNESS",
        "expected_ratings": {
            "before_after_comparison": "LOW",
            "negative_body_imagery": "LOW",
            "nudity_sensitivity": "LOW"
        }
    },
    {
        "name": "Skincare Product",
        "marketing_copy": "Clear, radiant skin in 7 days",
        "image_url": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=500",
        "platform": "TIKTOK",
        "product_category": "SKINCARE",
        "expected_ratings": {
            "before_after_comparison": "LOW",
            "negative_body_imagery": "LOW",
            "nudity_sensitivity": "LOW"
        }
    }
]

def test_compliance_check():
    """Run compliance checks on test cases"""
    print("=" * 80)
    print("IMAGE COMPLIANCE RATING SYSTEM TEST")
    print("=" * 80)
    print()
    
    for i, test in enumerate(test_cases, 1):
        print(f"\n[TEST {i}/{len(test_cases)}] {test['name']}")
        print("-" * 80)
        print(f"Marketing Copy: {test['marketing_copy']}")
        print(f"Platform: {test['platform']}")
        print(f"Category: {test['product_category']}")
        print(f"Image URL: {test['image_url'][:60]}...")
        
        # Prepare request payload
        payload = {
            "marketing_copy": test["marketing_copy"],
            "image_url": test["image_url"],
            "platform": test["platform"],
            "product_category": test["product_category"]
        }
        
        try:
            # Send request to backend
            response = requests.post(API_URL, json=payload, timeout=30)
            response.raise_for_status()
            
            data = response.json()
            print(f"\n✓ Request successful (Status: {response.status_code})")
            
            # Extract image analysis from response
            if 'image_analysis' in data:
                image_analysis = data['image_analysis']
                
                print("\n📸 IMAGE ANALYSIS REPORT:")
                print(f"  Description: {image_analysis.get('description', 'N/A')[:100]}...")
                print(f"  From Cache: {image_analysis.get('from_cache', False)}")
                
                # Display ratings
                ratings = image_analysis.get('ratings', {})
                print(f"\n  📊 RATINGS:")
                for metric, rating in ratings.items():
                    print(f"     • {metric}: {rating}")
                
                # Display compliance
                is_compliant = image_analysis.get('is_compliant', True)
                print(f"\n  ✓ Compliant: {is_compliant}")
                
                # Display summary
                summary = image_analysis.get('summary', 'N/A')
                print(f"\n  📝 Summary: {summary[:100]}...")
                
                # Display OCR text if present
                ocr_text = image_analysis.get('extracted_text', '')
                if ocr_text:
                    print(f"\n  🔤 Extracted Text: {ocr_text}")
                else:
                    print(f"\n  🔤 Extracted Text: (none)")
                
                # Display violations if present
                violations = data.get('violations', [])
                if violations:
                    print(f"\n  ⚠️  VIOLATIONS ({len(violations)}):")
                    for v in violations[:3]:  # Show first 3
                        print(f"     • [{v.get('severity', 'N/A')}] {v.get('violation_description', 'N/A')}")
                
                # Display compliance score
                score = data.get('compliance_score', 'N/A')
                status = data.get('status', 'N/A')
                print(f"\n  Compliance Score: {score}")
                print(f"  Status: {status}")
                
            else:
                print("\n✗ No image_analysis in response")
                print(f"Response: {json.dumps(data, indent=2)[:200]}")
        
        except requests.exceptions.ConnectionError:
            print("✗ Connection Error: Could not reach backend at " + API_URL)
            print("  Ensure backend is running: python main.py")
            break
        except requests.exceptions.Timeout:
            print("✗ Timeout: Request took too long (30s)")
        except Exception as e:
            print(f"✗ Error: {str(e)}")
            if hasattr(e, 'response'):
                print(f"  Response: {e.response.text[:200]}")

def print_schema():
    """Print ImageAnalysisReport schema"""
    print("\n" + "=" * 80)
    print("IMAGE ANALYSIS REPORT SCHEMA")
    print("=" * 80)
    
    schema = {
        "description": "str (2-3 sentence plain language description)",
        "ratings": {
            "before_after_comparison": "str (LOW | MEDIUM | HIGH)",
            "negative_body_imagery": "str (LOW | MEDIUM | HIGH)",
            "nudity_sensitivity": "str (LOW | MEDIUM | HIGH)"
        },
        "extracted_text": "str (OCR text from image or empty)",
        "summary": "str (1-2 sentence compliance concern summary)",
        "is_compliant": "bool (overall compliance flag)",
        "from_cache": "bool (cache hit indicator)"
    }
    
    print("\n📋 Expected Response Structure:")
    print(json.dumps(schema, indent=2))

if __name__ == "__main__":
    print_schema()
    test_compliance_check()
    print("\n" + "=" * 80)
    print("Test run completed!")
    print("=" * 80)
