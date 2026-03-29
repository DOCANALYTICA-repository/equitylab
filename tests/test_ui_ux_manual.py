"""
UI/UX Manual Testing Checklist
Interactive checklist for manual testing of UI/UX features
Run this to get step-by-step testing instructions
"""

def print_header(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def print_test(number, description):
    print(f"\n[{number}] {description}")

def get_confirmation(test_name):
    while True:
        response = input(f"     ✓ Pass / ✗ Fail / ⊙ Skip (p/f/s): ").lower()
        if response in ['p', 'f', 's']:
            return response
        print("     Please enter p (pass), f (fail), or s (skip)")

def run_manual_tests():
    results = {
        'passed': 0,
        'failed': 0,
        'skipped': 0,
        'details': []
    }
    
    print("\n" + "="*70)
    print("  EQUITYLAB UI/UX MANUAL TESTING CHECKLIST")
    print("  Make sure the Flask server is running at http://localhost:5000")
    print("="*70)
    
    input("\nPress Enter to start testing...")
    
    # 1. ONBOARDING & USER GUIDANCE
    print_header("1. ONBOARDING & USER GUIDANCE")
    
    tests = [
        ("1.1", "Open http://localhost:5000 in incognito mode\n     → Onboarding modal should appear automatically"),
        ("1.2", "Read through all 4 onboarding steps\n     → Content should be clear and helpful"),
        ("1.3", "Check 'Don't show again' and click 'Get Started'\n     → Modal should close"),
        ("1.4", "Refresh the page\n     → Onboarding should NOT appear again"),
        ("1.5", "Clear browser data, reload page\n     → Onboarding should appear again"),
        ("1.6", "Look for help icons (?) next to form fields\n     → At least 3 help icons should be visible"),
        ("1.7", "Click a help icon\n     → Popover with helpful text should appear"),
        ("1.8", "Click outside the popover\n     → Popover should close"),
        ("1.9", "Check analysis type checkboxes\n     → Each should have a description below it"),
        ("1.10", "Look for keyboard shortcuts button (⌨️) in bottom-right\n     → Button should be visible"),
    ]
    
    for test_num, test_desc in tests:
        print_test(test_num, test_desc)
        result = get_confirmation(test_num)
        if result == 'p':
            results['passed'] += 1
            results['details'].append(f"✓ {test_num} PASSED")
        elif result == 'f':
            results['failed'] += 1
            results['details'].append(f"✗ {test_num} FAILED")
        else:
            results['skipped'] += 1
            results['details'].append(f"⊙ {test_num} SKIPPED")
    
    # 2. FORM VALIDATION & INPUT
    print_header("2. FORM VALIDATION & INPUT")
    
    tests = [
        ("2.1", "Type 'reliance.ns' in ticker input (lowercase)\n     → Should auto-convert to RELIANCE.NS"),
        ("2.2", "Type 'RELIANCE' (without .NS) and tab out\n     → Validation warning should appear suggesting .NS or .BO"),
        ("2.3", "Add '.NS' to make it 'RELIANCE.NS'\n     → Green checkmark validation should appear"),
        ("2.4", "Look for 'Recent Searches' section\n     → Should appear if you've made searches before"),
        ("2.5", "Click a recent search ticker\n     → Should fill the input field"),
        ("2.6", "Move a weight slider\n     → Displayed number should update in real-time"),
        ("2.7", "Check/uncheck analysis type checkboxes\n     → Should toggle smoothly"),
        ("2.8", "Click 'Run Analysis' with valid ticker\n     → Form should submit"),
        ("2.9", "During submission, check submit button\n     → Should show 'Analyzing...' and be disabled"),
        ("2.10", "Wait for results to load\n     → Loading skeleton should appear, then results"),
    ]
    
    for test_num, test_desc in tests:
        print_test(test_num, test_desc)
        result = get_confirmation(test_num)
        if result == 'p':
            results['passed'] += 1
            results['details'].append(f"✓ {test_num} PASSED")
        elif result == 'f':
            results['failed'] += 1
            results['details'].append(f"✗ {test_num} FAILED")
        else:
            results['skipped'] += 1
            results['details'].append(f"⊙ {test_num} SKIPPED")
    
    # 3. INTERACTIVITY
    print_header("3. INTERACTIVITY (after analysis results load)")
    
    tests = [
        ("3.1", "Look for underlined technical terms (ROE, RSI, etc.)\n     → Terms should have dotted blue underline"),
        ("3.2", "Hover over an underlined term\n     → Tooltip with definition should appear"),
        ("3.3", "Move mouse away from term\n     → Tooltip should disappear"),
        ("3.4", "Tab to an underlined term and press Enter\n     → Tooltip should appear (keyboard accessible)"),
        ("3.5", "Look for copy buttons on insights/summaries\n     → Copy buttons should appear on hover or be visible"),
        ("3.6", "Click a copy button\n     → Button should change to 'Copied!' with green checkmark"),
        ("3.7", "Paste in a text editor\n     → Text should be copied correctly"),
        ("3.8", "Look for 'Expand All' / 'Collapse All' buttons\n     → Should be present near results"),
        ("3.9", "Click 'Collapse All'\n     → All sections should collapse"),
        ("3.10", "Click 'Expand All'\n     → All sections should expand"),
    ]
    
    for test_num, test_desc in tests:
        print_test(test_num, test_desc)
        result = get_confirmation(test_num)
        if result == 'p':
            results['passed'] += 1
            results['details'].append(f"✓ {test_num} PASSED")
        elif result == 'f':
            results['failed'] += 1
            results['details'].append(f"✗ {test_num} FAILED")
        else:
            results['skipped'] += 1
            results['details'].append(f"⊙ {test_num} SKIPPED")
    
    # 4. ACCESSIBILITY
    print_header("4. ACCESSIBILITY")
    
    tests = [
        ("4.1", "Press Tab key repeatedly from page load\n     → Should see blue focus outlines on interactive elements"),
        ("4.2", "Tab to a checkbox and press Space\n     → Checkbox should toggle"),
        ("4.3", "Tab to a weight slider and use Arrow keys\n     → Slider should move"),
        ("4.4", "Press Tab until focus is on 'Run Analysis' button, press Enter\n     → Form should submit"),
        ("4.5", "Press Escape key when a modal/tooltip is open\n     → Should close"),
        ("4.6", "Look for trend badges (↗ ↘ →) in results\n     → Icons should accompany colors (not just color)"),
        ("4.7", "Look for status indicators (✓ ✗ ⚠)\n     → Icons should be present alongside colors"),
        ("4.8", "Right-click page → Inspect → Check for console errors\n     → Should have NO red errors"),
        ("4.9", "Check if all images have alt text (if any images present)\n     → Alt text should be descriptive"),
        ("4.10", "Use browser's accessibility checker (Lighthouse/axe DevTools)\n     → Should score 90+ in accessibility"),
    ]
    
    for test_num, test_desc in tests:
        print_test(test_num, test_desc)
        result = get_confirmation(test_num)
        if result == 'p':
            results['passed'] += 1
            results['details'].append(f"✓ {test_num} PASSED")
        elif result == 'f':
            results['failed'] += 1
            results['details'].append(f"✗ {test_num} FAILED")
        else:
            results['skipped'] += 1
            results['details'].append(f"⊙ {test_num} SKIPPED")
    
    # 5. MOBILE RESPONSIVENESS
    print_header("5. MOBILE RESPONSIVENESS")
    
    tests = [
        ("5.1", "Open DevTools (F12) → Toggle device toolbar (Ctrl+Shift+M)\n     → Mobile view should activate"),
        ("5.2", "Select iPhone SE (375px) from device dropdown\n     → Layout should be mobile-friendly"),
        ("5.3", "Run an analysis on mobile view\n     → Bottom navigation bar should appear with 3 buttons"),
        ("5.4", "Click 'Top' button in bottom nav\n     → Should scroll to top of page"),
        ("5.5", "Click 'Expand' button\n     → All sections should expand"),
        ("5.6", "Click 'Collapse' button\n     → All sections should collapse"),
        ("5.7", "Try swiping left/right on results sections\n     → Should navigate between sections (may not work in DevTools)"),
        ("5.8", "Check if all touch targets are large enough\n     → Buttons should be easily tappable (44px+)"),
        ("5.9", "Switch to landscape mode\n     → Layout should adapt"),
        ("5.10", "Switch back to desktop view (1920x1080)\n     → Bottom nav should disappear, desktop layout should return"),
    ]
    
    for test_num, test_desc in tests:
        print_test(test_num, test_desc)
        result = get_confirmation(test_num)
        if result == 'p':
            results['passed'] += 1
            results['details'].append(f"✓ {test_num} PASSED")
        elif result == 'f':
            results['failed'] += 1
            results['details'].append(f"✗ {test_num} FAILED")
        else:
            results['skipped'] += 1
            results['details'].append(f"⊙ {test_num} SKIPPED")
    
    # 6. PROGRESSIVE DISCLOSURE
    print_header("6. PROGRESSIVE DISCLOSURE")
    
    tests = [
        ("6.1", "After analysis loads, look for 'Quick Summary' card at top\n     → Should show key highlights"),
        ("6.2", "Look for collapsible section headers\n     → Should have arrow icons"),
        ("6.3", "Click a collapsible header\n     → Section should expand/collapse with smooth animation"),
        ("6.4", "Click the header again\n     → Should toggle back"),
        ("6.5", "Look for 'Show More' buttons on long content\n     → Should be present if content is truncated"),
        ("6.6", "Click 'Show More'\n     → Full content should appear"),
        ("6.7", "Click 'Show Less'\n     → Content should collapse back to preview"),
        ("6.8", "Refresh page after analysis\n     → Collapsed sections should remember state"),
        ("6.9", "Check if quiz section has prominent callout\n     → Should have colorful 'Test Your Understanding' card"),
        ("6.10", "Click 'Take Quiz' button\n     → Should scroll to quiz section"),
    ]
    
    for test_num, test_desc in tests:
        print_test(test_num, test_desc)
        result = get_confirmation(test_num)
        if result == 'p':
            results['passed'] += 1
            results['details'].append(f"✓ {test_num} PASSED")
        elif result == 'f':
            results['failed'] += 1
            results['details'].append(f"✗ {test_num} FAILED")
        else:
            results['skipped'] += 1
            results['details'].append(f"⊙ {test_num} SKIPPED")
    
    # Print results
    print("\n\n" + "="*70)
    print("  MANUAL TESTING RESULTS")
    print("="*70)
    print(f"  Total Tests: {results['passed'] + results['failed'] + results['skipped']}")
    print(f"  ✓ Passed:    {results['passed']}")
    print(f"  ✗ Failed:    {results['failed']}")
    print(f"  ⊙ Skipped:   {results['skipped']}")
    print("="*70)
    
    if results['failed'] > 0:
        print("\n  FAILED TESTS:")
        for detail in results['details']:
            if '✗' in detail:
                print(f"    {detail}")
    
    # Save results to file
    with open('logs/manual_ui_ux_test_results.txt', 'w') as f:
        f.write("EQUITYLAB UI/UX MANUAL TEST RESULTS\n")
        f.write("="*70 + "\n\n")
        f.write(f"Total Tests: {results['passed'] + results['failed'] + results['skipped']}\n")
        f.write(f"Passed: {results['passed']}\n")
        f.write(f"Failed: {results['failed']}\n")
        f.write(f"Skipped: {results['skipped']}\n\n")
        f.write("Detailed Results:\n")
        f.write("-"*70 + "\n")
        for detail in results['details']:
            f.write(detail + "\n")
    
    print(f"\n  Results saved to: logs/manual_ui_ux_test_results.txt")
    print("="*70 + "\n")

if __name__ == "__main__":
    run_manual_tests()
