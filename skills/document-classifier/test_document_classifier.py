#!/usr/bin/env python3
"""Test script for document-classifier skill."""
import os
import sys
import subprocess
import tempfile
from pathlib import Path

# Add scripts to path
SCRIPT_DIR = Path(__file__).parent / "scripts"
CLASSIFY_SCRIPT = SCRIPT_DIR / "classify_pdf.py"


def create_test_pdf(output_path: str, pages: int = 2):
    """Create a simple test PDF."""
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4

    c = canvas.Canvas(output_path, pagesize=A4)
    for i in range(pages):
        c.drawString(100, 700, f"Test Document - Page {i+1}")
        c.drawString(100, 680, "This is a test PDF for document classification.")
        c.showPage()
    c.save()


def test_terbatas_label():
    """Test 1: Terbatas classification with label only."""
    print("\n=== Test 1: Terbatas with Label ===")
    with tempfile.TemporaryDirectory() as tmpdir:
        input_pdf = os.path.join(tmpdir, "test_input.pdf")
        create_test_pdf(input_pdf)

        cmd = [
            sys.executable, str(CLASSIFY_SCRIPT),
            input_pdf,
            "--classification", "Terbatas",
            "--unit", "DIPO",
            "--display", "label"
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        print(f"Exit code: {result.returncode}")
        print(f"Output: {result.stdout}")

        if result.returncode != 0:
            print(f"FAILED: {result.stderr}")
            return False

        # Verify output file exists
        import json
        output_data = json.loads(result.stdout)
        if not output_data.get("ok"):
            print(f"FAILED: {output_data.get('error')}")
            return False

        output_path = output_data["output"]
        if not os.path.exists(output_path):
            print(f"FAILED: Output file not created")
            return False

        # Verify filename format
        expected_pattern = "DIPO-T-"
        if expected_pattern not in os.path.basename(output_path):
            print(f"FAILED: Filename doesn't match expected pattern")
            return False

        print("PASSED: Terbatas label applied successfully")
        return True


def test_rahasia_without_password():
    """Test 2: Rahasia classification without password should fail."""
    print("\n=== Test 2: Rahasia without Password (should fail) ===")
    with tempfile.TemporaryDirectory() as tmpdir:
        input_pdf = os.path.join(tmpdir, "test_input.pdf")
        create_test_pdf(input_pdf)

        cmd = [
            sys.executable, str(CLASSIFY_SCRIPT),
            input_pdf,
            "--classification", "Rahasia",
            "--unit", "DIPO",
            "--display", "label,watermark"
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        print(f"Exit code: {result.returncode}")
        print(f"Output: {result.stdout}")

        if result.returncode == 0:
            print("FAILED: Should have rejected Rahasia without password")
            return False

        import json
        try:
            output_data = json.loads(result.stdout)
            if "Password required" in output_data.get("error", ""):
                print("PASSED: Correctly rejected Rahasia without password")
                return True
        except:
            pass

        print("FAILED: Wrong error message")
        return False


def test_rahasia_with_password():
    """Test 3: Rahasia classification with password should succeed."""
    print("\n=== Test 3: Rahasia with Password ===")
    with tempfile.TemporaryDirectory() as tmpdir:
        input_pdf = os.path.join(tmpdir, "test_input.pdf")
        create_test_pdf(input_pdf)

        cmd = [
            sys.executable, str(CLASSIFY_SCRIPT),
            input_pdf,
            "--classification", "Rahasia",
            "--unit", "DIPO",
            "--display", "label,watermark",
            "--password", "test123",
            "--edit-password", "edit456"
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        print(f"Exit code: {result.returncode}")
        print(f"Output: {result.stdout}")

        if result.returncode != 0:
            print(f"FAILED: {result.stderr}")
            return False

        import json
        output_data = json.loads(result.stdout)
        if not output_data.get("ok"):
            print(f"FAILED: {output_data.get('error')}")
            return False

        # Verify password protection
        if not output_data.get("password_protected"):
            print("FAILED: PDF not password protected")
            return False

        print("PASSED: Rahasia with password applied successfully")
        return True


def test_file_too_large():
    """Test 4: File exceeding 15MB should fail."""
    print("\n=== Test 4: File Too Large ===")
    with tempfile.TemporaryDirectory() as tmpdir:
        # Create a file just over 15MB
        large_pdf = os.path.join(tmpdir, "large.pdf")
        with open(large_pdf, "wb") as f:
            f.write(b"x" * (16 * 1024 * 1024))  # 16MB

        cmd = [
            sys.executable, str(CLASSIFY_SCRIPT),
            large_pdf,
            "--classification", "Biasa",
            "--unit", "DIPO"
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        print(f"Exit code: {result.returncode}")
        print(f"Output: {result.stdout}")

        if result.returncode == 0:
            print("FAILED: Should have rejected file > 15MB")
            return False

        import json
        try:
            output_data = json.loads(result.stdout)
            if "15 MB" in output_data.get("error", ""):
                print("PASSED: Correctly rejected file > 15MB")
                return True
        except:
            pass

        print("FAILED: Wrong error message")
        return False


def main():
    """Run all tests."""
    print("Document Classifier Test Suite")
    print("=" * 50)

    # Check dependencies
    try:
        import pypdf
        import reportlab
    except ImportError as e:
        print(f"FAILED: Missing dependencies: {e}")
        print("Install with: pip install pypdf reportlab cryptography")
        sys.exit(1)

    # Run tests
    tests = [
        test_terbatas_label,
        test_rahasia_without_password,
        test_rahasia_with_password,
        test_file_too_large,
    ]

    results = []
    for test in tests:
        try:
            results.append(test())
        except Exception as e:
            print(f"FAILED with exception: {e}")
            results.append(False)

    # Summary
    print("\n" + "=" * 50)
    print(f"Results: {sum(results)}/{len(results)} tests passed")

    if all(results):
        print("ALL TESTS PASSED")
        sys.exit(0)
    else:
        print("SOME TESTS FAILED")
        sys.exit(1)


if __name__ == "__main__":
    main()
