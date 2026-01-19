# EquityLab Integration Test Report

**Date:** 2026-01-17T04:43:54.841833Z  
**Endpoint:** POST /run-analysis  
**Base URL:** http://127.0.0.1:5000

---

## Summary

**Total Tests:** 41  
**Passed:** 41 ✓  
**Failed:** 0 ✗  
**Pass Rate:** 100.0%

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

**No failures** - All tests passed! ✓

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

1. All tests passing - ready for deployment
2. Consider adding more edge cases
3. Add performance benchmarks

---

**Generated:** 2026-01-17 10:13:54  
**Test Suite Version:** 1.0
