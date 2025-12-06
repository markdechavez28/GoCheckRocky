#!/usr/bin/env python3
"""
Test the fixed vision API implementation.

Tests:
1. JSON parsing robustness
2. Vision API message format correctness
3. Image analysis with proper metric detection
4. Error handling and fallbacks
"""

import requests
import json
from typing import Dict

BASE_URL = "http://localhost:8000"

def test_vision_api():
    """Test the vision API with a sample image."""
    
    print("\n" + "="*70)
    print("TESTING FIXED VISION API")
    print("="*70)
    
    # Use a public test image URL
    # This is a simple product image that should be compliant
    test_image_url = "https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400"
    
    payload = {
        "id": "test_vision_001",
        "marketing_copy": "Our premium product offers quality and value.",
        "image_url": test_image_url,
        "platform": "facebook",
        "product_category": "GENERAL"
    }
    
    print(f"\n📸 Testing with image: {test_image_url[:60]}...")
    print(f"\n📝 Submission payload:")
    print(json.dumps(payload, indent=2))
    
    try:
        response = requests.post(
            f"{BASE_URL}/api/check",
            json=payload,
            timeout=30
        )
        
        print(f"\n✓ HTTP {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n✅ Vision API Response Received")
            print(f"\nStatus: {result.get('status')}")
            print(f"Compliance Score: {result.get('compliance_score')}/100")
            
            # Check image analysis
            image_analysis = result.get('image_analysis', {})
            if image_analysis:
                print(f"\n📊 Image Analysis Results:")
                print(f"  From Cache: {image_analysis.get('from_cache', False)}")
                
                # Check detailed description
                desc = image_analysis.get('detailed_description', '')
                if desc:
                    desc_len = len(desc.split())
                    print(f"  ✓ Detailed Description: {desc_len} words")
                    print(f"    Preview: {desc[:150]}...")
                else:
                    print(f"  ❌ No detailed description (expected 200+ words)")
                
                # Check ratings
                ratings = image_analysis.get('ratings', {})
                if ratings:
                    print(f"\n  📈 Philippine Compliance Metrics:")
                    for metric, rating in ratings.items():
                        emoji = "🟢" if rating == "LOW" else "🟡" if rating == "MEDIUM" else "🔴"
                        print(f"    {emoji} {metric}: {rating}")
                else:
                    print(f"  ❌ No ratings found")
                
                # Check extracted text
                extracted_text = image_analysis.get('extracted_text', '')
                if extracted_text:
                    print(f"\n  📄 Extracted Text: {extracted_text[:100]}...")
                else:
                    print(f"\n  📄 Extracted Text: None (no text in image)")
                
                # Check violations
                violations_detected = image_analysis.get('violations_detected', [])
                if violations_detected:
                    print(f"\n  ⚠️  Violations Detected ({len(violations_detected)}):")
                    for v in violations_detected:
                        print(f"    - {v.get('metric')}: {v.get('severity')} - {v.get('reason')}")
                else:
                    print(f"\n  ✓ No violations detected")
                
                # Check compliance summary
                summary = image_analysis.get('compliance_summary', '')
                if summary:
                    print(f"\n  📋 Compliance Summary: {summary}")
            else:
                print(f"  ❌ No image analysis in response")
            
            # Check violations in compliance report
            violations = result.get('violations', [])
            print(f"\n🚨 Total Violations: {len(violations)}")
            if violations:
                for i, v in enumerate(violations[:3], 1):
                    print(f"  {i}. [{v.get('severity')}] {v.get('category')}")
                    print(f"     {v.get('violation_description')[:80]}...")
            
            print(f"\n{'='*70}")
            print("✓ TEST COMPLETED SUCCESSFULLY")
            print(f"{'='*70}\n")
            
            return True
        else:
            print(f"❌ Error: {response.status_code}")
            print(response.text[:500])
            return False
            
    except requests.Timeout:
        print(f"\n❌ Request timed out (>30s)")
        print("This might mean:")
        print("  - API quota exceeded (429 error)")
        print("  - Backend not responding")
        print("  - Image download timeout")
        return False
    except requests.RequestException as e:
        print(f"\n❌ Request failed: {str(e)}")
        return False
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        return False

def test_json_parsing():
    """Test the JSON parsing robustness."""
    print("\n" + "="*70)
    print("TESTING JSON PARSING ROBUSTNESS")
    print("="*70)
    
    from backend.compliance_engine import ImageComplianceChecker, PolicyEngine
    
    # Initialize checker
    try:
        policy_engine = PolicyEngine()
        checker = ImageComplianceChecker(policy_engine)
        
        # Test cases
        test_cases = [
            ("Raw JSON", '{"test": "value"}'),
            ("JSON in markdown", '```json\n{"test": "value"}\n```'),
            ("JSON with surrounding text", 'Here is JSON: {"test": "value"} end'),
            ("JSON in code block", '```\n{"test": "value"}\n```'),
        ]
        
        print("\nTesting JSON parsing with various formats:")
        for name, test_json in test_cases:
            result = checker._parse_json_response(test_json)
            status = "✓" if result else "❌"
            print(f"  {status} {name}")
        
        print(f"\n{'='*70}\n")
        
    except Exception as e:
        print(f"❌ Could not test JSON parsing: {e}")

if __name__ == "__main__":
    # Test JSON parsing
    test_json_parsing()
    
    # Test vision API
    success = test_vision_api()
    
    if not success:
        print("\n⚠️  Tests did not complete successfully")
        print("Check the backend logs for more information")
