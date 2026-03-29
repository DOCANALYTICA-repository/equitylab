# UI/UX Testing Guide

## Overview
Comprehensive test suite for EquityLab's UI/UX features, covering all recent enhancements including interactivity, accessibility, mobile responsiveness, and user guidance.

---

## Test Files

### 1. **test_ui_ux.py** - Automated Selenium Tests
Automated browser tests using Selenium WebDriver.

**Test Coverage:**
- ✅ Onboarding & User Guidance (10 tests)
- ✅ Form Validation & Input (5 tests)
- ✅ Interactivity Features (3 tests)
- ✅ Accessibility Compliance (6 tests)
- ✅ Mobile Responsiveness (4 tests)
- ✅ Progressive Disclosure (3 tests)
- ✅ Form Submission & Loading (3 tests)
- ✅ JavaScript Module Loading (2 tests)

**Total: 36 automated tests**

### 2. **test_ui_ux_manual.py** - Interactive Manual Tests
Step-by-step manual testing checklist with pass/fail tracking.

**Test Coverage:**
- ✅ Onboarding & User Guidance (10 tests)
- ✅ Form Validation & Input (10 tests)
- ✅ Interactivity (10 tests)
- ✅ Accessibility (10 tests)
- ✅ Mobile Responsiveness (10 tests)
- ✅ Progressive Disclosure (10 tests)

**Total: 60 manual tests**

---

## Prerequisites

### For Automated Tests (test_ui_ux.py)

1. **Flask server running:**
   ```bash
   cd /Users/Shiva_1/Desktop/EquityLab
   python3 run.py
   ```

2. **Install Selenium and WebDriver:**
   ```bash
   pip3 install selenium
   ```

3. **Install ChromeDriver:**
   ```bash
   # macOS (using Homebrew)
   brew install chromedriver
   
   # Or download from: https://chromedriver.chromium.org/
   ```

4. **Verify ChromeDriver:**
   ```bash
   chromedriver --version
   ```

### For Manual Tests (test_ui_ux_manual.py)

1. **Flask server running** (same as above)
2. **Web browser** (Chrome/Firefox/Safari)
3. **No additional dependencies**

---

## Running the Tests

### Automated Tests

**Run all UI/UX tests:**
```bash
cd /Users/Shiva_1/Desktop/EquityLab
python3 tests/test_ui_ux.py
```

**Expected output:**
```
test_01_onboarding_modal_appears_for_new_user (test_ui_ux.OnboardingTests) ... ok
test_02_onboarding_can_be_closed (test_ui_ux.OnboardingTests) ... ok
...
======================================================================
UI/UX TEST SUMMARY
======================================================================
Tests Run: 36
Successes: 34
Failures: 0
Errors: 2
======================================================================
```

**Run specific test class:**
```bash
# Only accessibility tests
python3 -m unittest tests.test_ui_ux.AccessibilityTests

# Only mobile tests
python3 -m unittest tests.test_ui_ux.MobileResponsivenessTests
```

**Run single test:**
```bash
python3 -m unittest tests.test_ui_ux.OnboardingTests.test_01_onboarding_modal_appears_for_new_user
```

### Manual Tests

**Run interactive checklist:**
```bash
cd /Users/Shiva_1/Desktop/EquityLab
python3 tests/test_ui_ux_manual.py
```

**Follow prompts:**
1. Open http://localhost:5000 in browser
2. Perform each test action described
3. Enter `p` (pass), `f` (fail), or `s` (skip)
4. Results saved to `logs/manual_ui_ux_test_results.txt`

---

## Test Categories Explained

### 1. Onboarding & User Guidance
Tests the first-time user experience and help features.

**What's tested:**
- Onboarding modal appears for new users
- Modal can be closed and "don't show again" works
- Help icons (?) are present and functional
- Analysis type descriptions are clear
- Keyboard shortcuts guide is accessible

### 2. Form Validation & Input
Tests form inputs, validation, and user feedback.

**What's tested:**
- Ticker input validates format (.NS / .BO required)
- Auto-uppercase conversion
- Real-time validation feedback (green checkmark, red warning)
- Recent searches display and quick-fill
- Weight sliders update displayed values
- Form submission with valid data

### 3. Interactivity
Tests dynamic features like tooltips and copy buttons.

**What's tested:**
- Technical terms are marked with dotted underlines
- Tooltips appear on hover/focus with definitions
- Copy-to-clipboard buttons work
- Visual feedback on copy (green "Copied!")
- Expand/collapse all sections functionality

### 4. Accessibility
Tests compliance with WCAG 2.1 standards.

**What's tested:**
- Skip-to-main-content link
- All inputs have labels
- ARIA attributes on interactive elements
- Keyboard navigation (Tab, Enter, Space, Esc)
- Focus indicators visible
- Screen reader announcements
- Color-independent indicators (icons + colors)
- High contrast mode support
- Reduced motion support

### 5. Mobile Responsiveness
Tests mobile-specific features and responsive design.

**What's tested:**
- Mobile viewport detection
- Touch-friendly controls (44px+ targets)
- Mobile bottom navigation bar
- Swipe gestures for section navigation
- Responsive layout at different breakpoints
- Orientation change handling

### 6. Progressive Disclosure
Tests information hierarchy and collapsible content.

**What's tested:**
- Quick summary card at top of results
- Collapsible sections expand/collapse smoothly
- Expand All / Collapse All controls
- "Show More" / "Show Less" for long content
- Quiz discoverability callout

---

## Common Issues & Troubleshooting

### Selenium Tests Fail

**Issue: "ChromeDriver not found"**
```bash
# Install ChromeDriver
brew install chromedriver

# Or add to PATH manually
export PATH=$PATH:/path/to/chromedriver
```

**Issue: "Connection refused" error**
- Ensure Flask server is running at http://localhost:5000
- Check if port 5000 is in use: `lsof -i :5000`

**Issue: Tests timeout**
- Increase wait times in test code
- Check internet connection (Yahoo Finance API may be slow)
- Run with `--headless` flag disabled to see browser window

### Manual Tests Fail

**Issue: Features not working as expected**
1. Hard refresh browser (Cmd+Shift+R / Ctrl+Shift+R)
2. Clear browser cache and localStorage
3. Check browser console for JavaScript errors (F12)
4. Verify all 17 JavaScript modules loaded

**Issue: Mobile features don't work**
- Use browser DevTools device emulator
- Test on actual mobile device for best results
- Swipe gestures may not work in DevTools

---

## Test Results Interpretation

### Automated Tests

**Exit Codes:**
- `0` = All tests passed
- `1` = One or more tests failed

**Verbosity levels:**
- `-v` = Show test names
- `-vv` = Show test names + detailed output

### Manual Tests

**Results saved to:**
`logs/manual_ui_ux_test_results.txt`

**Format:**
```
✓ 1.1 PASSED
✗ 1.2 FAILED
⊙ 1.3 SKIPPED
```

---

## Continuous Integration

To integrate into CI/CD pipeline:

```yaml
# .github/workflows/ui-tests.yml
name: UI/UX Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install selenium
        sudo apt-get install chromium-chromedriver
    
    - name: Start Flask server
      run: |
        python3 run.py &
        sleep 5
    
    - name: Run UI tests
      run: python3 tests/test_ui_ux.py
```

---

## Coverage Report

### Feature Coverage Matrix

| Feature Category | Automated | Manual | Total |
|------------------|-----------|--------|-------|
| Onboarding | 3 | 10 | 13 |
| Form Validation | 5 | 10 | 15 |
| Interactivity | 2 | 10 | 12 |
| Accessibility | 6 | 10 | 16 |
| Mobile | 4 | 10 | 14 |
| Progressive Disclosure | 3 | 10 | 13 |
| Form Submission | 3 | - | 3 |
| JS Module Loading | 2 | - | 2 |
| **TOTAL** | **36** | **60** | **96** |

### UI Component Coverage

- ✅ Stock ticker input
- ✅ Analysis type checkboxes
- ✅ Weight sliders
- ✅ Submit button
- ✅ Onboarding modal
- ✅ Help icons & popovers
- ✅ Tooltips
- ✅ Copy buttons
- ✅ Collapsible sections
- ✅ Mobile bottom navigation
- ✅ Keyboard shortcuts guide
- ✅ Recent searches
- ✅ Validation feedback
- ✅ Loading states
- ✅ Error messages

---

## Best Practices

### When to Run Tests

**Before committing:**
- Run automated tests to catch regressions
- Quick manual spot-check on key features

**Before releasing:**
- Full automated test suite
- Complete manual testing checklist
- Test on multiple browsers
- Test on actual mobile devices

**After adding new features:**
- Add new test cases to cover the feature
- Update manual checklist if applicable

### Writing New Tests

**Automated tests:**
```python
def test_new_feature(self):
    """Test description"""
    # 1. Set up test conditions
    # 2. Perform action
    # 3. Assert expected result
    # 4. Clean up if necessary
```

**Manual tests:**
```python
("X.Y", "Action to perform\n     → Expected result")
```

---

## Support & Issues

**Common test failures:**
1. Check Flask server is running
2. Verify ChromeDriver version matches Chrome
3. Clear browser cache/localStorage
4. Check for JavaScript console errors

**For new issues:**
1. Run with increased verbosity: `python3 -m unittest -v`
2. Disable headless mode to see browser
3. Check browser console (F12)
4. Review logs/manual_ui_ux_test_results.txt

---

## Future Enhancements

**Planned test additions:**
- Visual regression testing (Percy/BackstopJS)
- Performance testing (Lighthouse CI)
- Cross-browser testing (BrowserStack)
- Screen reader testing (NVDA/JAWS)
- Load testing (Locust)
- E2E testing (Playwright)

---

**Last Updated:** January 21, 2026  
**Test Suite Version:** 1.0  
**Coverage:** 96 tests across all UI/UX features
