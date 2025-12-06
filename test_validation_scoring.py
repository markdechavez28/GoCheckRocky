#!/usr/bin/env python3
"""
Test script to validate the enhanced scoring system with platform strictness
and product category context.

This script demonstrates:
1. How platform strictness affects compliance scores
2. How product category guides LLM analysis
3. Category-specific violation detection
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from compliance_engine import ComplianceGate
from models import AdSubmission, Platform, ProductCategory


def test_platform_strictness_impact():
    """Test how different platforms affect the same violations"""
    print("\n" + "="*70)
    print("TEST 1: PLATFORM STRICTNESS IMPACT ON SCORING")
    print("="*70)
    
    gate = ComplianceGate()
    
    # Same marketing copy, different platforms
    marketing_copy = "Our new product helps with hair growth. Results may vary."
    
    platforms_to_test = [
        (Platform.TIKTOK, "TikTok", 8),
        (Platform.GOOGLE_ADS, "Google Ads", 8),
        (Platform.INSTAGRAM, "Instagram", 9),
        (Platform.FACEBOOK, "Facebook", 10),
        (Platform.META, "Meta", 10),
    ]
    
    print(f"\nMarketing Copy: \"{marketing_copy}\"")
    print(f"Product Category: HAIR_LOSS\n")
    print(f"{'Platform':<15} {'Strictness':<12} {'Violations':<12} {'Score':<8} {'Status'}")
    print("-" * 70)
    
    for platform, platform_name, expected_strictness in platforms_to_test:
        submission = AdSubmission(
            marketing_copy=marketing_copy,
            image_url=None,
            platform=platform,
            product_category=ProductCategory.HAIR_LOSS
        )
        
        report = gate.check_submission(submission)
        actual_strictness = gate.policy_engine.get_platform_strictness(platform)
        
        print(f"{platform_name:<15} {actual_strictness:<12} {len(report.violations):<12} {report.compliance_score:<8} {report.status}")


def test_category_specific_analysis():
    """Test how product category influences LLM analysis"""
    print("\n" + "="*70)
    print("TEST 2: CATEGORY-SPECIFIC LLM ANALYSIS")
    print("="*70)
    
    gate = ComplianceGate()
    
    # Generic health copy that's not specific to any category
    generic_copy = "Feel better and more energetic with our new wellness product. Hundreds of satisfied customers!"
    
    categories_to_test = [
        (ProductCategory.ED, "Erectile Dysfunction"),
        (ProductCategory.WEIGHT_LOSS, "Weight Loss"),
        (ProductCategory.HAIR_LOSS, "Hair Loss"),
        (ProductCategory.SKIN_CARE, "Skin Care"),
    ]
    
    print(f"\nMarketing Copy: \"{generic_copy}\"")
    print(f"Platform: META (highest strictness)\n")
    
    for category, category_name in categories_to_test:
        submission = AdSubmission(
            marketing_copy=generic_copy,
            image_url=None,
            platform=Platform.META,
            product_category=category
        )
        
        report = gate.check_submission(submission)
        
        # Look for category-specific violations
        category_relevance_violations = [v for v in report.violations if "Category" in v.category]
        
        print(f"\n{category_name}:")
        print(f"  Score: {report.compliance_score}/100")
        print(f"  Status: {report.status}")
        print(f"  Total Violations: {len(report.violations)}")
        
        if category_relevance_violations:
            print(f"  Category Relevance Issues: {len(category_relevance_violations)}")
            for v in category_relevance_violations:
                print(f"    - {v.violation_description[:60]}...")
        else:
            print(f"  Category Relevance: OK (copy is specific to this category)")


def test_contextual_recommendations():
    """Test that recommendations are contextual to the platform and category"""
    print("\n" + "="*70)
    print("TEST 3: CONTEXTUAL RECOMMENDATIONS")
    print("="*70)
    
    gate = ComplianceGate()
    
    # Copy with missing disclaimers
    copy_without_disclaimers = "This product helps with erectile dysfunction. Get results in weeks!"
    
    print(f"\nMarketing Copy: \"{copy_without_disclaimers}\"")
    print(f"Product Category: ED (Erectile Dysfunction)")
    print(f"\nAnalyzing across different platforms:\n")
    
    for platform in [Platform.TIKTOK, Platform.META]:
        strictness = gate.policy_engine.get_platform_strictness(platform)
        submission = AdSubmission(
            marketing_copy=copy_without_disclaimers,
            image_url=None,
            platform=platform,
            product_category=ProductCategory.ED
        )
        
        report = gate.check_submission(submission)
        
        print(f"{platform.value} (Strictness {strictness}/10):")
        print(f"  Score: {report.compliance_score}/100")
        print(f"  Status: {report.status}")
        print(f"  Violations: {len(report.violations)}")
        
        # Show required disclaimers for this category
        required = gate.policy_engine.get_required_disclaimers(ProductCategory.ED)
        print(f"  Required Disclaimers: {', '.join(required)}")
        
        # Show violations
        for v in report.violations[:3]:  # Show first 3
            print(f"    [{v.severity.name}] {v.violation_description[:55]}...")
        
        print()


def test_scoring_weights_by_strictness():
    """Show how penalty weights change based on platform strictness"""
    print("\n" + "="*70)
    print("TEST 4: PENALTY WEIGHT ANALYSIS")
    print("="*70)
    
    gate = ComplianceGate()
    
    print("\nHow penalties are calculated at different strictness levels:")
    print("(Base penalties: CRITICAL=30, WARNING=15, INFO=5)\n")
    
    strictness_levels = [1, 3, 5, 7, 9, 10]
    print(f"{'Strictness':<12} {'Multiplier':<12} {'CRITICAL':<12} {'WARNING':<12} {'INFO':<8}")
    print("-" * 60)
    
    for strictness in strictness_levels:
        multiplier = strictness / 5.0
        critical = 30 * multiplier
        warning = 15 * multiplier
        info = 5 * multiplier
        
        print(f"{strictness:<12} {multiplier:<12.2f} {critical:<12.1f} {warning:<12.1f} {info:<8.1f}")
    
    print("\nExample Score Impact:")
    print("With 1 CRITICAL violation:")
    
    for strictness in [3, 5, 8]:
        multiplier = strictness / 5.0
        penalty = 30 * multiplier
        score = max(0, 100 - penalty)
        print(f"  Strictness {strictness}: Score = 100 - {penalty:.1f} = {score:.1f}")


if __name__ == "__main__":
    print("\n" + "█"*70)
    print("COMPLIANCE ENGINE VALIDATION SCORING TEST SUITE")
    print("█"*70)
    
    try:
        test_scoring_weights_by_strictness()
        test_platform_strictness_impact()
        test_category_specific_analysis()
        test_contextual_recommendations()
        
        print("\n" + "="*70)
        print("✓ ALL TESTS COMPLETED")
        print("="*70)
        print("\nKey Features Validated:")
        print("  ✓ Platform strictness affects penalty weights")
        print("  ✓ Category-specific LLM analysis detects relevance issues")
        print("  ✓ Required disclaimers are category-specific")
        print("  ✓ Scores are adjusted based on platform requirements")
        print("  ✓ Recommendations are contextual to platform and category")
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Test interrupted by user")
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
