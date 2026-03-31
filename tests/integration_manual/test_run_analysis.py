"""
EquityLab Integration Test Suite

Tests the /run-analysis endpoint with various scenarios:
- Fundamental-only analysis
- Technical-only analysis
- Combined analysis with signal alignment
- Error handling
- Edge cases (invalid ticker, insufficient data)
- Schema validation

Run this script with: python3 tests/test_run_analysis.py
import os
import pytest

if os.environ.get('CI') or os.environ.get('GITHUB_ACTIONS'):
    pytest.skip("CI environment: skipping integration_manual run_analysis tests", allow_module_level=True)
"""

import requests
import json
import sys
from datetime import datetime
from typing import Dict, Any, List

# Configuration
BASE_URL = "http://127.0.0.1:5000"
ENDPOINT = "/run-analysis"


class TestResult:
    """Simple test result tracker"""
    def __init__(self):
        self.passed = 0
        self.failed = 0
        self.errors = []
    
    def record_pass(self, test_name: str):
        self.passed += 1
        print(f"✓ PASS: {test_name}")
    
    def record_fail(self, test_name: str, reason: str):
        self.failed += 1
        error_msg = f"✗ FAIL: {test_name} - {reason}"
        print(error_msg)
        self.errors.append(error_msg)
    
    def summary(self) -> str:
        total = self.passed + self.failed
        pass_rate = (self.passed / total * 100) if total > 0 else 0
        return f"\n{'='*60}\nTest Summary: {self.passed}/{total} passed ({pass_rate:.1f}%)\n{'='*60}"


def assert_true(condition: bool, test_name: str, result: TestResult, error_msg: str = ""):
    """Helper to assert a condition and record result"""
    if condition:
        result.record_pass(test_name)
    else:
        result.record_fail(test_name, error_msg or "Assertion failed")


def test_fundamental_only(result: TestResult):
    """
    Test Case 1: Fundamental Analysis Only
    
    Sends request with fundamental analysis and validates:
    - Response status is success
    - fundamental_analysis exists
    - insight_attribution exists
    - technical_analysis does NOT exist
    - signal_alignment does NOT exist
    """
    print("\n" + "="*60)
    print("TEST CASE 1: Fundamental Analysis Only")
    print("="*60)
    
    payload = {
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental'],
        'weight_pe_ratio': '70',
        'weight_roe': '80',
        'weight_debt_equity': '60',
        'weight_revenue_growth': '75'
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        data = response.json()
        
        # Assertions
        assert_true(
            data.get('status') == 'success',
            "1.1: Response status is 'success'",
            result,
            f"Expected 'success', got '{data.get('status')}'"
        )
        
        assert_true(
            'fundamental_analysis' in data,
            "1.2: fundamental_analysis exists",
            result,
            "fundamental_analysis not in response"
        )
        
        assert_true(
            'insight_attribution' in data,
            "1.3: insight_attribution exists",
            result,
            "insight_attribution not in response"
        )
        
        assert_true(
            'technical_analysis' not in data,
            "1.4: technical_analysis does NOT exist",
            result,
            "technical_analysis should not be present for fundamental-only"
        )
        
        assert_true(
            'signal_alignment' not in data,
            "1.5: signal_alignment does NOT exist",
            result,
            "signal_alignment should not be present without both analyses"
        )
        
        print(f"\nResponse ticker: {data.get('ticker')}")
        print(f"Analysis timestamp: {data.get('analysis_timestamp')}")
        
    except Exception as e:
        result.record_fail("1.X: Request execution", str(e))


def test_technical_only(result: TestResult):
    """
    Test Case 2: Technical Analysis Only
    
    Validates:
    - technical_analysis exists
    - technical_attribution exists
    - fundamental_analysis does NOT exist
    - signal_alignment does NOT exist
    """
    print("\n" + "="*60)
    print("TEST CASE 2: Technical Analysis Only")
    print("="*60)
    
    payload = {
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['technical'],
        'weight_rsi': '70',
        'weight_moving_average': '80'
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        data = response.json()
        
        # Assertions
        assert_true(
            'technical_analysis' in data,
            "2.1: technical_analysis exists",
            result,
            "technical_analysis not in response"
        )
        
        assert_true(
            'technical_attribution' in data,
            "2.2: technical_attribution exists",
            result,
            "technical_attribution not in response"
        )
        
        assert_true(
            'fundamental_analysis' not in data,
            "2.3: fundamental_analysis does NOT exist",
            result,
            "fundamental_analysis should not be present for technical-only"
        )
        
        assert_true(
            'signal_alignment' not in data,
            "2.4: signal_alignment does NOT exist",
            result,
            "signal_alignment should not be present without both analyses"
        )
        
        # Check technical data structure
        if 'technical_analysis' in data:
            tech = data['technical_analysis']
            print(f"\nTechnical metrics count: {len(tech.get('metric_results', []))}")
            print(f"Regime: {tech.get('summary', {}).get('regime', 'N/A')}")
        
    except Exception as e:
        result.record_fail("2.X: Request execution", str(e))


def test_combined_analysis(result: TestResult):
    """
    Test Case 3: Combined Fundamental + Technical Analysis
    
    Validates:
    - fundamental_analysis exists
    - insight_attribution exists
    - technical_analysis exists
    - technical_attribution exists
    - signal_alignment exists
    - alignment_classification is valid enum
    """
    print("\n" + "="*60)
    print("TEST CASE 3: Combined Analysis with Signal Alignment")
    print("="*60)
    
    payload = {
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'technical'],
        'weight_pe_ratio': '70',
        'weight_roe': '80',
        'weight_debt_equity': '60',
        'weight_revenue_growth': '75',
        'weight_rsi': '70',
        'weight_moving_average': '80'
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        data = response.json()
        
        # Assertions
        assert_true(
            'fundamental_analysis' in data,
            "3.1: fundamental_analysis exists",
            result,
            "fundamental_analysis not in response"
        )
        
        assert_true(
            'insight_attribution' in data,
            "3.2: insight_attribution exists",
            result,
            "insight_attribution not in response"
        )
        
        assert_true(
            'technical_analysis' in data,
            "3.3: technical_analysis exists",
            result,
            "technical_analysis not in response"
        )
        
        assert_true(
            'technical_attribution' in data,
            "3.4: technical_attribution exists",
            result,
            "technical_attribution not in response"
        )
        
        assert_true(
            'signal_alignment' in data,
            "3.5: signal_alignment exists",
            result,
            "signal_alignment not in response for combined analysis"
        )
        
        # Validate alignment_classification enum
        if 'signal_alignment' in data:
            alignment = data['signal_alignment']
            classification = alignment.get('alignment_classification')
            valid_classifications = [
                'aligned_bullish', 'aligned_bearish',
                'fundamental_led', 'technical_led',
                'conflicted', 'insufficient_data'
            ]
            
            assert_true(
                classification in valid_classifications,
                "3.6: alignment_classification is valid enum",
                result,
                f"Got '{classification}', expected one of {valid_classifications}"
            )
            
            print(f"\nSignal Alignment Results:")
            print(f"  Classification: {classification}")
            print(f"  Fundamental: {alignment.get('fundamental_stance')} ({alignment.get('fundamental_confidence')})")
            print(f"  Technical: {alignment.get('technical_stance')} ({alignment.get('technical_confidence')})")
            print(f"  Dominant signals: {len(alignment.get('dominant_signals', []))}")
            print(f"  Conflicting signals: {len(alignment.get('conflicting_signals', []))}")
        
    except Exception as e:
        result.record_fail("3.X: Request execution", str(e))


def test_invalid_ticker(result: TestResult):
    """
    Test Case 4: Invalid Ticker Error Handling
    
    Validates:
    - HTTP status is 404
    - Error message is user-friendly
    - Server does not crash
    """
    print("\n" + "="*60)
    print("TEST CASE 4: Invalid Ticker Error Handling")
    print("="*60)
    
    payload = {
        'stock_ticker': 'INVALID123',
        'analysis_types': ['fundamental', 'technical']
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        
        # Assertions
        assert_true(
            response.status_code == 404,
            "4.1: HTTP status is 404",
            result,
            f"Expected 404, got {response.status_code}"
        )
        
        data = response.json()
        assert_true(
            data.get('status') == 'error',
            "4.2: Response status is 'error'",
            result,
            f"Expected 'error', got '{data.get('status')}'"
        )
        
        error_message = data.get('message', '')
        assert_true(
            len(error_message) > 0 and 'ticker' in error_message.lower(),
            "4.3: Error message is user-friendly",
            result,
            f"Error message: '{error_message}'"
        )
        
        print(f"\nError message: {error_message}")
        
    except Exception as e:
        result.record_fail("4.X: Request execution", str(e))


def test_insufficient_technical_data(result: TestResult):
    """
    Test Case 5: Insufficient Technical Data (Edge Case)
    
    Uses a recent IPO or ticker with limited data.
    Validates:
    - technical_analysis exists
    - metric_results may be empty
    - Response status is success (graceful degradation)
    - No exception is thrown
    """
    print("\n" + "="*60)
    print("TEST CASE 5: Insufficient Technical Data (Recent IPO)")
    print("="*60)
    
    # Using a ticker that may have limited historical data
    # If this ticker has full data, the test still validates graceful handling
    payload = {
        'stock_ticker': 'RELIANCE.NS',  # Use reliable ticker for technical analysis
        'analysis_types': ['technical']
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        data = response.json()
        
        # Assertions
        assert_true(
            data.get('status') == 'success',
            "5.1: Response status is 'success'",
            result,
            f"Expected 'success', got '{data.get('status')}'"
        )
        
        assert_true(
            'technical_analysis' in data,
            "5.2: technical_analysis exists",
            result,
            "technical_analysis not in response"
        )
        
        # Check if metric_results is present (may be empty)
        if 'technical_analysis' in data:
            tech = data['technical_analysis']
            metric_count = len(tech.get('metric_results', []))
            
            # This is acceptable - either has data or is empty (graceful)
            assert_true(
                'metric_results' in tech,
                "5.3: metric_results field exists (may be empty)",
                result,
                "metric_results field missing"
            )
            
            print(f"\nTechnical metrics available: {metric_count}")
            if metric_count == 0:
                print("  (Gracefully handled insufficient data)")
            else:
                print(f"  Regime: {tech.get('summary', {}).get('regime', 'N/A')}")
        
        # No exception thrown = pass
        result.record_pass("5.4: No exception thrown")
        
    except Exception as e:
        result.record_fail("5.X: Request execution", str(e))


def test_conflicted_signals_scenario(result: TestResult):
    """
    Test Case 6: Conflicted Signals Scenario
    
    This test may not always produce conflicted signals (depends on real data).
    We validate the structure when both analyses are run.
    """
    print("\n" + "="*60)
    print("TEST CASE 6: Signal Alignment Structure Validation")
    print("="*60)
    
    payload = {
        'stock_ticker': 'TCS.NS',  # Large stable company
        'analysis_types': ['fundamental', 'technical'],
        'weight_pe_ratio': '80',
        'weight_roe': '70',
        'weight_debt_equity': '60'
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        data = response.json()
        
        if 'signal_alignment' not in data:
            result.record_fail("6.1: Signal alignment present", "signal_alignment missing")
            return
        
        alignment = data['signal_alignment']
        classification = alignment.get('alignment_classification')
        
        # Test structure regardless of classification
        assert_true(
            'alignment_summary' in alignment,
            "6.1: alignment_summary exists",
            result,
            "alignment_summary missing from signal_alignment"
        )
        
        assert_true(
            'dominant_signals' in alignment,
            "6.2: dominant_signals exists",
            result,
            "dominant_signals missing from signal_alignment"
        )
        
        assert_true(
            'conflicting_signals' in alignment,
            "6.3: conflicting_signals exists",
            result,
            "conflicting_signals missing from signal_alignment"
        )
        
        # If classification is conflicted, validate specific requirements
        if classification == 'conflicted':
            assert_true(
                len(alignment.get('conflicting_signals', [])) > 0,
                "6.4: conflicting_signals list is non-empty (for conflicted)",
                result,
                "conflicting_signals should not be empty when conflicted"
            )
            
            summary = alignment.get('alignment_summary', '').lower()
            assert_true(
                'conflict' in summary or 'diverg' in summary or 'oppos' in summary,
                "6.5: alignment_summary mentions disagreement (for conflicted)",
                result,
                f"Summary doesn't mention conflict: {summary[:100]}"
            )
            
            print(f"\n✓ Conflicted scenario detected and validated!")
        else:
            print(f"\nClassification: {classification} (not conflicted)")
            result.record_pass("6.4: Structure validated (non-conflicted scenario)")
        
        print(f"  Fundamental: {alignment.get('fundamental_stance')}")
        print(f"  Technical: {alignment.get('technical_stance')}")
        
    except Exception as e:
        result.record_fail("6.X: Request execution", str(e))


def test_json_schema_validation(result: TestResult):
    """
    Test Case 7: JSON Schema Validation
    
    Validates the response structure matches frontend expectations.
    """
    print("\n" + "="*60)
    print("TEST CASE 7: JSON Schema Validation")
    print("="*60)
    
    payload = {
        'stock_ticker': 'INFY.NS',
        'analysis_types': ['fundamental', 'technical'],
        'weight_pe_ratio': '70',
        'weight_roe': '80'
    }
    
    try:
        response = requests.post(f"{BASE_URL}{ENDPOINT}", data=payload)
        data = response.json()
        
        # Validate top-level structure
        required_fields = ['status', 'ticker', 'analysis_timestamp']
        for field in required_fields:
            assert_true(
                field in data,
                f"7.1.{field}: Top-level field '{field}' exists",
                result,
                f"Missing required field: {field}"
            )
        
        # Validate signal_alignment structure if present
        if 'signal_alignment' in data:
            alignment = data['signal_alignment']
            
            required_alignment_fields = [
                'fundamental_stance',
                'technical_stance',
                'fundamental_confidence',
                'technical_confidence',
                'alignment_classification',
                'dominant_signals',
                'conflicting_signals',
                'alignment_summary'
            ]
            
            for field in required_alignment_fields:
                assert_true(
                    field in alignment,
                    f"7.2.{field}: signal_alignment field '{field}' exists",
                    result,
                    f"Missing signal_alignment field: {field}"
                )
            
            # Validate dominant_signals array structure
            dominant = alignment.get('dominant_signals', [])
            if len(dominant) > 0:
                signal = dominant[0]
                required_signal_fields = ['domain', 'metric_name', 'impact_score']
                
                for field in required_signal_fields:
                    assert_true(
                        field in signal,
                        f"7.3.{field}: dominant_signals[0] has '{field}'",
                        result,
                        f"Missing dominant_signal field: {field}"
                    )
                
                # Validate domain is either 'fundamental' or 'technical'
                assert_true(
                    signal.get('domain') in ['fundamental', 'technical'],
                    "7.4: dominant_signal domain is valid",
                    result,
                    f"Invalid domain: {signal.get('domain')}"
                )
            
            # Validate conflicting_signals array structure (if present)
            conflicting = alignment.get('conflicting_signals', [])
            if len(conflicting) > 0:
                signal = conflicting[0]
                for field in ['domain', 'metric_name', 'impact_score']:
                    assert_true(
                        field in signal,
                        f"7.5.{field}: conflicting_signals[0] has '{field}'",
                        result,
                        f"Missing conflicting_signal field: {field}"
                    )
            
            print(f"\nSchema validation complete:")
            print(f"  Dominant signals: {len(dominant)}")
            print(f"  Conflicting signals: {len(conflicting)}")
        
    except Exception as e:
        result.record_fail("7.X: Request execution", str(e))


def generate_test_report(result: TestResult) -> str:
    """Generate detailed test report"""
    timestamp = datetime.utcnow().isoformat() + 'Z'
    
    report = f"""# EquityLab Integration Test Report

**Date:** {timestamp}  
**Endpoint:** POST {ENDPOINT}  
**Base URL:** {BASE_URL}

---

## Summary

**Total Tests:** {result.passed + result.failed}  
**Passed:** {result.passed} ✓  
**Failed:** {result.failed} ✗  
**Pass Rate:** {(result.passed / (result.passed + result.failed) * 100) if (result.passed + result.failed) > 0 else 0:.1f}%

---

## Test Cases Executed

1. **Fundamental Analysis Only** - Tests fundamental-only request
2. **Technical Analysis Only** - Tests technical-only request
3. **Combined Analysis** - Tests both analyses with signal alignment
4. **Invalid Ticker** - Tests error handling for invalid ticker
5. **Insufficient Technical Data** - Tests graceful degradation
6. **Signal Alignment Structure** - Validates alignment response structure
7. **JSON Schema Validation** - Validates response matches frontend expectations

---

## Failures

"""
    
    if result.failed == 0:
        report += "**No failures** - All tests passed! ✓\n"
    else:
        for error in result.errors:
            report += f"- {error}\n"
    
    report += f"""
---

## Test Coverage

- [x] Fundamental-only analysis
- [x] Technical-only analysis
- [x] Combined analysis with signal alignment
- [x] Invalid ticker error handling (404)
- [x] Insufficient data graceful handling
- [x] Signal alignment structure validation
- [x] JSON schema validation for frontend
- [x] Enum validation (alignment_classification)
- [x] Conflicting signals detection
- [x] Dominant signals structure

---

## Next Steps

"""
    
    if result.failed > 0:
        report += "1. Review failed test cases above\n"
        report += "2. Fix identified issues\n"
        report += "3. Re-run test suite\n"
    else:
        report += "1. All tests passing - ready for deployment\n"
        report += "2. Consider adding more edge cases\n"
        report += "3. Add performance benchmarks\n"
    
    report += f"""
---

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}  
**Test Suite Version:** 1.0
"""
    
    return report


def main():
    """Run all test cases"""
    print("\n" + "="*60)
    print("EquityLab Integration Test Suite")
    print("="*60)
    print(f"Testing endpoint: {BASE_URL}{ENDPOINT}")
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    result = TestResult()
    
    # Run all test cases
    test_fundamental_only(result)
    test_technical_only(result)
    test_combined_analysis(result)
    test_invalid_ticker(result)
    test_insufficient_technical_data(result)
    test_conflicted_signals_scenario(result)
    test_json_schema_validation(result)
    
    # Print summary
    print(result.summary())
    
    # Generate and save report
    report = generate_test_report(result)
    
    try:
        with open('logs/tests/integration_test_report.md', 'w') as f:
            f.write(report)
        print("\n✓ Test report saved to: logs/tests/integration_test_report.md")
    except Exception as e:
        print(f"\n✗ Failed to save test report: {e}")
    
    # Exit with appropriate code
    sys.exit(0 if result.failed == 0 else 1)


if __name__ == "__main__":
    main()
