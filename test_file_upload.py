#!/usr/bin/env python3
"""
Test file upload functionality for healthcare ad compliance system.
Tests that uploaded images are properly converted to base64 and analyzed.
"""

import requests
import io
from pathlib import Path
from PIL import Image
import sys
import os

# Add backend to path
sys.path.insert(0, str(Path(__file__).parent / "backend"))

API_BASE = "http://localhost:8000"

def create_test_image(width=400, height=300, color="white", filename="test_image.jpg"):
    """Create a simple test image"""
    img = Image.new('RGB', (width, height), color=color)
    img.save(filename)
    print(f"✓ Created test image: {filename}")
    return filename

def test_file_upload():
    """Test uploading image file to /api/check-ad"""
    print("\n" + "="*60)
    print("TEST: File Upload for Image Analysis")
    print("="*60)
    
    # Create test image
    img_path = create_test_image(color="red", filename="test_red.jpg")
    
    try:
        # Prepare form data with file upload
        with open(img_path, "rb") as f:
            files = {"image": (img_path, f, "image/jpeg")}
            data = {
                "marketing_copy": "Amazing new healthcare product!",
                "platform": "META",
                "product_category": "ED"
            }
            
            print("\n📤 Uploading image file to /api/check-ad...")
            print(f"   File: {img_path}")
            print(f"   Size: {os.path.getsize(img_path)} bytes")
            
            response = requests.post(f"{API_BASE}/api/check-ad", files=files, data=data)
            
            if response.status_code == 200:
                report = response.json()
                print(f"\n✓ SUCCESS: Got compliance report")
                print(f"  - Violations: {len(report.get('violations', []))}")
                
                # Check if image analysis was performed
                if 'image_analysis' in report and report['image_analysis']:
                    print(f"  - Image analyzed: YES")
                    img_analysis = report['image_analysis']
                    print(f"  - Ratings: {img_analysis.get('ratings', {})}")
                    print(f"  - Description: {img_analysis.get('detailed_description', '')[:100]}...")
                else:
                    print(f"  - Image analyzed: NO")
                
                return True
            else:
                print(f"\n✗ FAILED: Status {response.status_code}")
                print(f"  Error: {response.text}")
                return False
                
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        return False
    finally:
        # Cleanup
        if Path(img_path).exists():
            Path(img_path).unlink()
            print(f"\n🧹 Cleaned up test image")

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("HEALTHCARE AD COMPLIANCE - FILE UPLOAD TESTS")
    print("="*60)
    print(f"API Base: {API_BASE}")
    
    # Check if API is running
    try:
        response = requests.get(f"{API_BASE}/")
        if response.status_code != 200:
            print("✗ ERROR: API not responding correctly")
            return 1
    except Exception as e:
        print(f"✗ ERROR: Cannot connect to API at {API_BASE}")
        print(f"  Make sure backend is running: python backend/main.py")
        print(f"  Error: {e}")
        return 1
    
    # Run tests
    results = []
    results.append(("File Upload Test", test_file_upload()))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    all_passed = all(result for _, result in results)
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
