"""
ImageComplianceChecker - Quick Usage Examples

This file demonstrates how to use the ImageComplianceChecker class
for various image compliance analysis scenarios.
"""

# ============================================================================
# EXAMPLE 1: Basic Image Analysis
# ============================================================================

from compliance_engine import PolicyEngine, ImageComplianceChecker
from models import ProductCategory

# Initialize
policy_engine = PolicyEngine()
image_checker = ImageComplianceChecker(policy_engine)

# Analyze a weight loss image
result = image_checker.analyze_image(
    image_url="https://example.com/before-after-weight-loss.jpg",
    category=ProductCategory.WEIGHT_LOSS
)

# Check results
print(f"Compliance Score: {result['compliance_score']}/100")
print(f"Status: {'✅ PASS' if result['compliance_score'] >= 85 else '⚠️ REVIEW' if result['compliance_score'] >= 70 else '❌ FAIL'}")
print(f"Analysis Method: {result['details']['analysis_method']}")

# Display violations
for violation in result['violations']:
    print(f"\n{violation.severity}: {violation.category}")
    print(f"  Issue: {violation.violation_description}")
    print(f"  Fix: {violation.suggested_fix}")


# ============================================================================
# EXAMPLE 2: Integration with Full Compliance Gate
# ============================================================================

from compliance_engine import ComplianceGate
from models import AdSubmission, Platform

# Create compliance gate (includes image + text checking)
gate = ComplianceGate()

# Create a complete ad submission
submission = AdSubmission(
    marketing_copy="Lose weight fast! Our proven formula works! Results may vary.",
    image_url="https://example.com/weight-loss-transformation.jpg",
    platform=Platform.FACEBOOK,
    product_category=ProductCategory.WEIGHT_LOSS
)

# Run comprehensive compliance check
report = gate.check_submission(submission)

print(f"\n{'='*60}")
print(f"COMPLIANCE REPORT")
print(f"{'='*60}")
print(f"Score: {report.compliance_score}/100")
print(f"Status: {report.status}")
print(f"Text Summary: {report.text_summary}")

if report.image_analysis:
    print(f"\nImage Analysis:")
    print(f"  - Compliance Score: {report.image_analysis['compliance_score']}/100")
    print(f"  - Before/After: {'Yes' if report.image_analysis['details']['has_before_after'] else 'No'}")
    print(f"  - Negative Imagery: {'Yes' if report.image_analysis['details']['has_negative_imagery'] else 'No'}")

print(f"\nViolations ({len(report.violations)} total):")
for v in report.violations:
    print(f"  • [{v.severity}] {v.category}: {v.violation_description}")

print(f"\nRecommended Actions:")
for action in report.recommended_actions:
    print(f"  → {action}")


# ============================================================================
# EXAMPLE 3: Category-Specific Analysis
# ============================================================================

# Different categories have different rules
categories_to_test = [
    (ProductCategory.WEIGHT_LOSS, "weight-loss-before-after.jpg"),
    (ProductCategory.HAIR_LOSS, "hair-regrowth-results.jpg"),
    (ProductCategory.MUSCLE_BUILDING, "muscle-transformation.jpg"),
    (ProductCategory.PROSTATE_HEALTH, "medical-diagram.jpg"),
    (ProductCategory.SEXUAL_WELLNESS, "wellness-product.jpg"),
]

print(f"\n{'='*60}")
print(f"CATEGORY-SPECIFIC ANALYSIS")
print(f"{'='*60}")

for category, image_name in categories_to_test:
    image_url = f"https://example.com/{image_name}"
    
    result = image_checker.analyze_image(image_url, category)
    
    score = result['compliance_score']
    status = "✅ PASS" if score >= 85 else "⚠️ REVIEW" if score >= 70 else "❌ FAIL"
    
    print(f"\n{category.value:20} | Score: {score:5.1f} | {status}")
    print(f"  Category Issues: {', '.join(result['details']['category_issues']) if result['details']['category_issues'] else 'None'}")


# ============================================================================
# EXAMPLE 4: Cache Management
# ============================================================================

print(f"\n{'='*60}")
print(f"CACHE MANAGEMENT")
print(f"{'='*60}")

# Get cache stats before
stats_before = image_checker.get_cache_stats()
print(f"\nBefore Analysis:")
print(f"  In-memory cache: {stats_before['in_memory_cache_size']} images")
print(f"  Persistent cache: {stats_before.get('persistent_cache_entries', 'N/A')} entries")

# Analyze same image twice to demonstrate caching
image_url = "https://example.com/test-image.jpg"
category = ProductCategory.WEIGHT_LOSS

print(f"\nFirst analysis (calls API, saves to cache)...")
result1 = image_checker.analyze_image(image_url, category, use_cache=True)
print(f"  From cache: {result1['from_cache']}")

print(f"\nSecond analysis (same image, retrieved from cache)...")
result2 = image_checker.analyze_image(image_url, category, use_cache=True)
print(f"  From cache: {result2['from_cache']}")

# Get cache stats after
stats_after = image_checker.get_cache_stats()
print(f"\nAfter Analysis:")
print(f"  In-memory cache: {stats_after['in_memory_cache_size']} images")
print(f"  Persistent cache: {stats_after.get('persistent_cache_entries', 'N/A')} entries")


# ============================================================================
# EXAMPLE 5: Error Handling and Edge Cases
# ============================================================================

print(f"\n{'='*60}")
print(f"ERROR HANDLING")
print(f"{'='*60}")

# Test with invalid URL
print(f"\nAnalyzing invalid URL...")
result = image_checker.analyze_image(
    "https://invalid-url-that-does-not-exist-12345.com/image.jpg",
    ProductCategory.HAIR_LOSS
)

if 'error' in result:
    print(f"  Error: {result['error']}")
else:
    print(f"  Violations found: {len(result['violations'])}")
    print(f"  Analysis method: {result['details']['analysis_method']}")

# Test with very large file (>20MB)
print(f"\nAnalyzing oversized image (>20MB)...")
result = image_checker.analyze_image(
    "https://example.com/huge-image-100mb.jpg",
    ProductCategory.SKIN_CARE,
    fetch_image=True  # This will trigger size check
)

print(f"  Violations: {len(result['violations'])}")
if 'error' in result:
    print(f"  Error: {result['error']}")


# ============================================================================
# EXAMPLE 6: Batch Processing Multiple Images
# ============================================================================

print(f"\n{'='*60}")
print(f"BATCH PROCESSING")
print(f"{'='*60}")

# Process multiple images efficiently
submissions = [
    ("weight-loss-1.jpg", ProductCategory.WEIGHT_LOSS),
    ("weight-loss-2.jpg", ProductCategory.WEIGHT_LOSS),
    ("hair-loss-1.jpg", ProductCategory.HAIR_LOSS),
    ("muscle-1.jpg", ProductCategory.MUSCLE_BUILDING),
]

print(f"\nProcessing {len(submissions)} images...")

results = []
for image_name, category in submissions:
    image_url = f"https://example.com/{image_name}"
    result = image_checker.analyze_image(image_url, category, use_cache=True)
    results.append((image_name, category, result))
    print(f"  ✓ {image_name:25} Score: {result['compliance_score']:5.1f}")

# Summary
print(f"\nBatch Summary:")
total_violations = sum(len(r[2]['violations']) for r in results)
avg_score = sum(r[2]['compliance_score'] for r in results) / len(results)
print(f"  Total violations: {total_violations}")
print(f"  Average score: {avg_score:.1f}")


# ============================================================================
# EXAMPLE 7: Vision API Features
# ============================================================================

print(f"\n{'='*60}")
print(f"VISION API FEATURES")
print(f"{'='*60}")

# Analyze with detailed vision output
result = image_checker.analyze_image(
    "https://example.com/complex-image.jpg",
    ProductCategory.ANTI_AGING_MEN
)

print(f"\nVision Analysis Results:")
print(f"  Before/After detected: {result['details']['has_before_after']}")
print(f"  Negative imagery: {result['details']['has_negative_imagery']}")
print(f"  Nudity risk: {result['details']['has_nudity_risk']}")
print(f"  Analysis method: {result['details']['analysis_method']}")
print(f"  Overall confidence: {result['confidence']:.1%}")

if result['details']['category_issues']:
    print(f"\n  Category-Specific Issues:")
    for issue in result['details']['category_issues']:
        print(f"    - {issue}")


# ============================================================================
# EXAMPLE 8: Advanced Options
# ============================================================================

print(f"\n{'='*60}")
print(f"ADVANCED OPTIONS")
print(f"{'='*60}")

# Option 1: Disable caching for sensitive analysis
print(f"\nDisabling cache for one-time analysis...")
result = image_checker.analyze_image(
    "https://example.com/image.jpg",
    ProductCategory.PROSTATE_HEALTH,
    use_cache=False  # Always reanalyze
)
print(f"  From cache: {result['from_cache']}")

# Option 2: Fetch and encode image for more robust processing
print(f"\nFetching image for base64 encoding...")
result = image_checker.analyze_image(
    "https://example.com/image.jpg",
    ProductCategory.SEXUAL_WELLNESS,
    fetch_image=True  # Download and encode
)
print(f"  Analysis method: {result['details']['analysis_method']}")

# Option 3: Check cache statistics
print(f"\nCache Statistics:")
stats = image_checker.get_cache_stats()
for key, value in stats.items():
    print(f"  {key}: {value}")


# ============================================================================
# EXAMPLE 9: Clearing Cache
# ============================================================================

print(f"\n{'='*60}")
print(f"CACHE MAINTENANCE")
print(f"{'='*60}")

# Clear only expired entries (30+ days old)
print(f"\nClearing expired cache entries...")
result = image_checker.clear_cache(expired_only=True)
print(f"  Persistent entries cleared: {result.get('persistent_deleted', 0)}")

# Clear all cache
print(f"\nClearing entire cache...")
result = image_checker.clear_cache(expired_only=False)
print(f"  Persistent entries cleared: {result.get('persistent_deleted', 0)}")
print(f"  In-memory cache cleared: {result.get('in_memory_cleared', False)}")


# ============================================================================
# EXAMPLE 10: Production-Ready Implementation
# ============================================================================

print(f"\n{'='*60}")
print(f"PRODUCTION-READY IMPLEMENTATION")
print(f"{'='*60}")

import logging
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def analyze_ad_submission(submission: AdSubmission) -> dict:
    """
    Production-ready function to analyze ad submission.
    
    Includes error handling, logging, and comprehensive reporting.
    """
    try:
        gate = ComplianceGate()
        
        logger.info(f"Analyzing submission for {submission.product_category.value}")
        logger.info(f"Platform: {submission.platform.value}")
        
        # Run comprehensive check
        report = gate.check_submission(submission)
        
        logger.info(f"Analysis complete - Score: {report.compliance_score}%, Status: {report.status}")
        
        return {
            'success': True,
            'submission_id': report.submission_id,
            'score': report.compliance_score,
            'status': report.status,
            'violations': [
                {
                    'severity': v.severity.value,
                    'category': v.category,
                    'description': v.violation_description,
                    'fix': v.suggested_fix
                }
                for v in report.violations
            ],
            'timestamp': datetime.now().isoformat()
        }
    
    except Exception as e:
        logger.error(f"Error analyzing submission: {str(e)}")
        return {
            'success': False,
            'error': str(e),
            'timestamp': datetime.now().isoformat()
        }

# Example usage
print(f"\nProduction-ready analysis...")
submission = AdSubmission(
    marketing_copy="Achieve your weight loss goals with our proven program!",
    image_url="https://example.com/testimonial.jpg",
    platform=Platform.INSTAGRAM,
    product_category=ProductCategory.WEIGHT_LOSS
)

result = analyze_ad_submission(submission)
print(f"Result: {result}")


print(f"\n{'='*60}")
print(f"All examples completed successfully!")
print(f"{'='*60}")
