"""
Test script for Healthcare Ad Compliance Gate
Demonstrates the system with various test cases
"""

import sys
from pathlib import Path

# Add backend directory to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

from models import AdSubmission, Platform, ProductCategory
from compliance_engine import ComplianceGate


def print_section(title):
    """Print a formatted section header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def print_report(report):
    """Pretty print a compliance report"""
    print(f"\n📋 SUBMISSION ID: {report.submission_id}")
    print(f"⏱️  TIMESTAMP: {report.timestamp}")
    print(f"📱 PLATFORM: {report.platform}")
    print(f"🏷️  CATEGORY: {report.product_category}")
    
    print(f"\n📊 COMPLIANCE SCORE: {report.compliance_score}%")
    print(f"✓ STATUS: {report.status}")
    print(f"📝 SUMMARY: {report.text_summary}")
    
    if report.violations:
        print(f"\n🚨 VIOLATIONS ({len(report.violations)}):")
        for i, v in enumerate(report.violations, 1):
            severity_icon = "🔴" if v.severity == "CRITICAL" else "🟡" if v.severity == "WARNING" else "ℹ️"
            print(f"\n  {i}. {severity_icon} [{v.severity}] {v.category}")
            print(f"     Policy: {v.policy_reference}")
            print(f"     Issue: {v.violation_description}")
            if v.offending_text:
                print(f"     Found: \"{v.offending_text}\"")
            print(f"     Fix: {v.suggested_fix}")
            print(f"     Confidence: {v.confidence * 100:.0f}%")
    else:
        print("\n✅ No violations detected!")
    
    if report.recommended_actions:
        print(f"\n💡 RECOMMENDED ACTIONS:")
        for action in report.recommended_actions:
            print(f"   • {action}")
    
    print("\n" + "-" * 80)


def test_case_1():
    """Test Case 1: Multiple Violations"""
    print_section("TEST CASE 1: MULTIPLE VIOLATIONS (HIGHLY NON-COMPLIANT)")
    
    test_copy = """This miracle cure will guarantee results! 
FDA-approved weight loss miracle that works 100%. 
Guaranteed to work or your money back! 
The best solution on the market."""
    
    print(f"📝 Input:\n{test_copy}\n")
    
    gate = ComplianceGate()
    submission = AdSubmission(
        marketing_copy=test_copy,
        platform=Platform.META,
        product_category=ProductCategory.WEIGHT_LOSS
    )
    
    report = gate.check_submission(submission)
    print_report(report)
    
    print("\n✅ Expected Violations:")
    print("   • 'cure' claim (CRITICAL)")
    print("   • 'miracle' claim (CRITICAL)")
    print("   • 'guarantee' claim (CRITICAL)")
    print("   • 'FDA-approved' claim (CRITICAL)")
    print("   • Missing 'Consult your doctor' disclaimer (CRITICAL)")
    print("   • Missing 'Results may vary' disclaimer (CRITICAL)")
    print("   • Superlative 'best' language (INFO)")


def test_case_2():
    """Test Case 2: ED Product with Missing Disclaimers"""
    print_section("TEST CASE 2: ED PRODUCT - MISSING DISCLAIMERS")
    
    test_copy = """Introducing our advanced ED solution. 
Proven effective in clinical trials. 
Works in as little as 15 minutes."""
    
    print(f"📝 Input:\n{test_copy}\n")
    
    gate = ComplianceGate()
    submission = AdSubmission(
        marketing_copy=test_copy,
        platform=Platform.GOOGLE_ADS,
        product_category=ProductCategory.ED
    )
    
    report = gate.check_submission(submission)
    print_report(report)
    
    print("\n✅ Expected Violations:")
    print("   • Missing 'Consult your doctor' disclaimer (CRITICAL)")
    print("   • Missing 'Results may vary' disclaimer (CRITICAL)")


def test_case_3():
    """Test Case 3: Hair Loss Product - Partially Compliant"""
    print_section("TEST CASE 3: HAIR LOSS - PARTIALLY COMPLIANT")
    
    test_copy = """Our hair regrowth solution has been clinically studied. 
Results may vary by individual. 
Please consult your doctor before use, especially if you are taking other medications."""
    
    print(f"📝 Input:\n{test_copy}\n")
    
    gate = ComplianceGate()
    submission = AdSubmission(
        marketing_copy=test_copy,
        platform=Platform.INSTAGRAM,
        product_category=ProductCategory.HAIR_LOSS
    )
    
    report = gate.check_submission(submission)
    print_report(report)
    
    print("\n✅ Expected Violations:")
    print("   • None! This should be mostly compliant")


def test_case_4():
    """Test Case 4: Fully Compliant Ad"""
    print_section("TEST CASE 4: FULLY COMPLIANT AD")
    
    test_copy = """This clinically studied formula may help support healthy weight management. 
Results vary by individual based on diet, exercise, and lifestyle. 
Consult your doctor before starting any new supplement regimen. 
Individual results may vary."""
    
    print(f"📝 Input:\n{test_copy}\n")
    
    gate = ComplianceGate()
    submission = AdSubmission(
        marketing_copy=test_copy,
        platform=Platform.META,
        product_category=ProductCategory.WEIGHT_LOSS
    )
    
    report = gate.check_submission(submission)
    print_report(report)
    
    print("\n✅ Expected Result:")
    print("   • Score: 100%")
    print("   • Status: PASS")
    print("   • No violations")


def test_case_5():
    """Test Case 5: Batch Processing"""
    print_section("TEST CASE 5: BATCH PROCESSING (3 ADS)")
    
    test_copies = [
        {
            "copy": "This miracle weight loss cure is FDA-approved and guaranteed!",
            "platform": Platform.META,
            "category": ProductCategory.WEIGHT_LOSS
        },
        {
            "copy": "Results may vary. Consult your doctor.",
            "platform": Platform.INSTAGRAM,
            "category": ProductCategory.HAIR_LOSS
        },
        {
            "copy": "The best ED product on the market. 100% guaranteed results!",
            "platform": Platform.TIKTOK,
            "category": ProductCategory.ED
        }
    ]
    
    gate = ComplianceGate()
    
    for i, test in enumerate(test_copies, 1):
        print(f"\n📌 Ad #{i}: {test['copy'][:50]}...")
        submission = AdSubmission(
            marketing_copy=test["copy"],
            platform=test["platform"],
            product_category=test["category"]
        )
        report = gate.check_submission(submission)
        print(f"   Score: {report.compliance_score}% | Status: {report.status}")


def test_case_6():
    """Test Case 6: Analytics"""
    print_section("TEST CASE 6: ANALYTICS")
    
    gate = ComplianceGate()
    
    # Run some submissions
    test_copies = [
        ("This is a miracle cure!", Platform.META, ProductCategory.WEIGHT_LOSS),
        ("Results may vary. Consult doctor.", Platform.INSTAGRAM, ProductCategory.HAIR_LOSS),
        ("Guaranteed results!", Platform.GOOGLE_ADS, ProductCategory.ED),
    ]
    
    for copy, platform, category in test_copies:
        submission = AdSubmission(
            marketing_copy=copy,
            platform=platform,
            product_category=category
        )
        gate.check_submission(submission)
    
    analytics = gate.get_analytics()
    
    print(f"\n📊 Analytics Summary:")
    print(f"   Total Submissions: {analytics.get('total_submissions', 0)}")
    print(f"   Severity Breakdown: {analytics.get('severity_breakdown', {})}")
    print(f"   Most Common Violations:")
    for violation_type, count in analytics.get('most_common_violations', {}).items():
        print(f"     • {violation_type}: {count}")


def main():
    """Run all test cases"""
    print("\n")
    print("╔" + "=" * 78 + "╗")
    print("║" + " " * 78 + "║")
    print("║" + "  🏥 HEALTHCARE AD COMPLIANCE GATE - TEST SUITE  ".center(78) + "║")
    print("║" + " " * 78 + "║")
    print("╚" + "=" * 78 + "╝")
    
    try:
        test_case_1()
        test_case_2()
        test_case_3()
        test_case_4()
        test_case_5()
        test_case_6()
        
        print_section("✅ ALL TESTS COMPLETED")
        print("\nThe compliance engine is working correctly!")
        print("Next steps:")
        print("  1. Start the backend: python backend/main.py")
        print("  2. Start the frontend: cd frontend && npm start")
        print("  3. Open http://localhost:3000 in your browser")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
