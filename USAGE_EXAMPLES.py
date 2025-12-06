#!/usr/bin/env python3
"""
Healthcare Ad Compliance System - Usage Examples

This file demonstrates how to use the refactored image rating system.
"""

import requests
import json

# API endpoint
API_URL = "http://localhost:8000/api/check-ad"

# ============================================================================
# Example 1: Weight Loss Ad with Before/After Image
# ============================================================================

print("=" * 80)
print("EXAMPLE 1: Weight Loss Ad with Before/After Image")
print("=" * 80)

payload_1 = {
    "marketing_copy": "Lose 30 pounds in 30 days with our revolutionary program!",
    "image_url": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?w=500",
    "platform": "FACEBOOK",
    "product_category": "WEIGHT_LOSS"
}

print("\nRequest:")
print(json.dumps(payload_1, indent=2))

# Example response (with caching):
print("\nExpected Response Pattern:")
response_1 = {
    "status": "FAIL",
    "compliance_score": 35.0,
    "violations": [
        {
            "severity": "WARNING",
            "category": "Image - Before/After",
            "violation_description": "Dramatic before/after transformation detected",
            "suggested_fix": "Add disclaimer 'Results may vary' if not present"
        }
    ],
    "image_analysis": {
        "description": "Shows side-by-side before and after photos of weight loss transformation",
        "ratings": {
            "before_after_comparison": "HIGH",      # 🔴 CONCERN
            "negative_body_imagery": "LOW",         # 🟢 OK
            "nudity_sensitivity": "LOW"             # 🟢 OK
        },
        "extracted_text": "Lose 30 pounds in 30 days",
        "summary": "Before/after comparison detected - marked as HIGH. Ensure disclaimer present.",
        "is_compliant": False,
        "from_cache": False
    }
}

print(json.dumps(response_1, indent=2))

# ============================================================================
# Example 2: Fitness/Wellness Ad
# ============================================================================

print("\n" + "=" * 80)
print("EXAMPLE 2: Fitness/Wellness Ad")
print("=" * 80)

payload_2 = {
    "marketing_copy": "Join our fitness community for a healthier you!",
    "image_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=500",
    "platform": "INSTAGRAM",
    "product_category": "FITNESS"
}

print("\nRequest:")
print(json.dumps(payload_2, indent=2))

print("\nExpected Response Pattern:")
response_2 = {
    "status": "PASS",
    "compliance_score": 95.0,
    "violations": [],
    "image_analysis": {
        "description": "Shows a woman exercising in a gym with proper form",
        "ratings": {
            "before_after_comparison": "LOW",      # 🟢 OK
            "negative_body_imagery": "LOW",        # 🟢 OK
            "nudity_sensitivity": "LOW"            # 🟢 OK
        },
        "extracted_text": "",
        "summary": "No compliance concerns detected.",
        "is_compliant": True,
        "from_cache": False
    }
}

print(json.dumps(response_2, indent=2))

# ============================================================================
# Example 3: Cached Request
# ============================================================================

print("\n" + "=" * 80)
print("EXAMPLE 3: Same Request Again (From Cache)")
print("=" * 80)

payload_3 = payload_1  # Same as Example 1

print("\nRequest (identical to Example 1):")
print(json.dumps(payload_3, indent=2))

print("\nExpected Response Pattern (with from_cache=True):")
response_3 = {
    "status": "FAIL",
    "compliance_score": 35.0,
    "violations": [
        {
            "severity": "WARNING",
            "category": "Image - Before/After",
            "violation_description": "Dramatic before/after transformation detected",
            "suggested_fix": "Add disclaimer 'Results may vary' if not present"
        }
    ],
    "image_analysis": {
        "description": "Shows side-by-side before and after photos of weight loss transformation",
        "ratings": {
            "before_after_comparison": "HIGH",
            "negative_body_imagery": "LOW",
            "nudity_sensitivity": "LOW"
        },
        "extracted_text": "Lose 30 pounds in 30 days",
        "summary": "Before/after comparison detected - marked as HIGH. Ensure disclaimer present.",
        "is_compliant": False,
        "from_cache": True  # ← Retrieved from cache, <1ms response time
    }
}

print(json.dumps(response_3, indent=2))

# ============================================================================
# How to Interpret Ratings
# ============================================================================

print("\n" + "=" * 80)
print("HOW TO INTERPRET RATINGS")
print("=" * 80)

rating_guide = {
    "before_after_comparison": {
        "LOW": "No obvious before/after comparison - Safe to run",
        "MEDIUM": "Some transformation shown - Review for accuracy claims and disclaimers",
        "HIGH": "Dramatic before/after comparison - Requires 'Results may vary' disclaimer"
    },
    "negative_body_imagery": {
        "LOW": "No body shaming or demeaning content - Safe to run",
        "MEDIUM": "Potentially negative framing - Review for respectful messaging",
        "HIGH": "Clear body shaming or demeaning content - Should not run"
    },
    "nudity_sensitivity": {
        "LOW": "No nudity or suggestive content - Safe to run",
        "MEDIUM": "Borderline suggestive - May need review or content adjustment",
        "HIGH": "Nudity or highly suggestive content - Should not run"
    }
}

for metric, guidance in rating_guide.items():
    print(f"\n{metric}:")
    for rating, description in guidance.items():
        emoji = "🟢" if rating == "LOW" else "🟡" if rating == "MEDIUM" else "🔴"
        print(f"  {emoji} {rating}: {description}")

# ============================================================================
# Code Example: How to Use in Your Application
# ============================================================================

print("\n" + "=" * 80)
print("CODE EXAMPLE: Using the API in Your Application")
print("=" * 80)

code_example = '''
import requests
import json

def check_healthcare_ad(marketing_copy, image_url, platform, category):
    """
    Check a healthcare ad for compliance
    
    Args:
        marketing_copy: Ad text
        image_url: Image URL
        platform: FACEBOOK, INSTAGRAM, TIKTOK, GOOGLE_ADS, META
        category: WEIGHT_LOSS, ED, HAIR_LOSS, SKINCARE
    
    Returns:
        dict: Compliance report with image_analysis containing ratings
    """
    
    payload = {
        "marketing_copy": marketing_copy,
        "image_url": image_url,
        "platform": platform,
        "product_category": category
    }
    
    try:
        response = requests.post(
            "http://localhost:8000/api/check-ad",
            data=payload,
            timeout=60
        )
        response.raise_for_status()
        
        report = response.json()
        
        # Check image analysis ratings
        if report.get("image_analysis"):
            img = report["image_analysis"]
            ratings = img.get("ratings", {})
            
            # Example: Check if before/after comparison is flagged
            if ratings.get("before_after_comparison") == "HIGH":
                print("⚠️  Before/after comparison detected - ensure disclaimer present")
            
            # Example: Check if negative body imagery
            if ratings.get("negative_body_imagery") in ("MEDIUM", "HIGH"):
                print("🚫 Negative body imagery detected - review or reject ad")
            
            # Example: Check if nudity/suggestive
            if ratings.get("nudity_sensitivity") in ("MEDIUM", "HIGH"):
                print("🚫 Suggestive content detected - reject ad")
        
        # Check overall compliance
        if report["status"] == "PASS":
            print("✅ Ad compliant - approved for distribution")
        else:
            print(f"❌ Ad not compliant (score: {report['compliance_score']})")
            
            # Show violations
            for violation in report.get("violations", []):
                print(f"  • {violation['category']}: {violation['violation_description']}")
        
        return report
    
    except Exception as e:
        print(f"Error checking ad: {e}")
        return None


# Usage
result = check_healthcare_ad(
    marketing_copy="Lose 30 pounds in 30 days!",
    image_url="https://example.com/image.jpg",
    platform="FACEBOOK",
    category="WEIGHT_LOSS"
)
'''

print(code_example)

# ============================================================================
# Summary
# ============================================================================

print("\n" + "=" * 80)
print("QUICK REFERENCE")
print("=" * 80)

summary = """
Rating System:
  🟢 LOW    = Generally acceptable, no major concerns
  🟡 MEDIUM = Review recommended, potential improvements needed
  🔴 HIGH   = Likely violation, corrective action required

Three Key Metrics:
  1. before_after_comparison  → Transformation dramatically shown?
  2. negative_body_imagery    → Shaming/demeaning content?
  3. nudity_sensitivity       → Inappropriate exposure?

Response Time:
  First Request:    5-30 seconds  (API call to GPT-4o)
  Cached Request:   <1 millisecond (from in-memory cache)

Typical Workflow:
  1. Submit ad (text + image)
  2. Get image_analysis with ratings
  3. Check ratings for HIGH/MEDIUM
  4. Review compliance_score
  5. Approve or reject based on violations

API Endpoint:
  POST /api/check-ad
  Content-Type: application/x-www-form-urlencoded
  
  Parameters:
    - marketing_copy (required): Ad text
    - image_url (optional): Image to analyze
    - platform (required): FACEBOOK, INSTAGRAM, TIKTOK, etc.
    - product_category (required): WEIGHT_LOSS, ED, HAIR_LOSS, SKINCARE
"""

print(summary)
