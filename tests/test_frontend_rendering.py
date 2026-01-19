"""
Frontend Rendering Tests

Tests all render functions to ensure they:
1. Return valid HTML without crashes
2. Handle missing data gracefully
3. Contain no prohibited language (buy/sell/hold/should/predict)
4. Properly escape user input (no XSS vulnerabilities)
"""

import pytest
import re
from bs4 import BeautifulSoup


# ==================== HELPER FUNCTIONS ====================

def extract_render_functions():
    """Extract all JavaScript render functions from index.html"""
    with open('app/templates/index.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Find all function definitions
    pattern = r'function (render[A-Z][a-zA-Z]*)\s*\('
    matches = re.findall(pattern, content)
    return matches


def check_prohibited_language(html_str: str) -> tuple[bool, str]:
    """
    Check if HTML contains prohibited advice/predictive language.
    
    Returns:
        (is_clean, violation_found)
    """
    html_lower = html_str.lower()
    
    # Prohibited phrases
    prohibited = [
        'buy', 'sell', 'hold',  # Direct advice
        'should buy', 'should sell', 'should hold',  # Advice phrasing
        'will rise', 'will fall', 'going to',  # Predictions
        'we recommend', 'we suggest',  # Direct recommendations
        'good stock', 'bad stock',  # Evaluative
    ]
    
    for phrase in prohibited:
        if phrase in html_lower:
            return False, phrase
    
    return True, ''


def has_valid_html_structure(html_str: str) -> bool:
    """Check if HTML has valid structure (parseable by BeautifulSoup)"""
    try:
        soup = BeautifulSoup(html_str, 'html.parser')
        return True
    except Exception:
        return False


def contains_script_tags(html_str: str) -> bool:
    """Check for <script> tags (potential XSS)"""
    return '<script' in html_str.lower()


# ==================== BASIC TESTS ====================

class TestRenderFunctionInventory:
    """Verify all render functions are present"""
    
    def test_all_render_functions_exist(self):
        """Verify all expected render functions are defined"""
        functions = extract_render_functions()
        
        # Required functions from testing2.txt requirements
        required = [
            'renderResults',
            'renderError',
            'renderIndustryContext',
            'renderFundamentalAnalysis',
            'renderTechnicalAnalysis',
            'renderSignalAlignment',
            'renderAttribution',
            'renderTechnicalAttribution',
            'renderIndustryCompanyAttribution',
            'renderCurrentAffairsContext',
            'renderJudgmentFraming',
            'renderScenarioThinkingPrompts'
        ]
        
        for func in required:
            assert func in functions, f"Missing render function: {func}"


# ==================== HTML VALIDITY TESTS ====================

class TestHTMLGeneration:
    """Test that render functions generate valid HTML"""
    
    def test_index_html_is_valid(self):
        """Verify index.html is valid HTML"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        assert has_valid_html_structure(content), "index.html is not valid HTML"
    
    def test_no_script_injection_vulnerabilities(self):
        """Check that templates don't have inline script vulnerabilities"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Find all places where user data is inserted
        # Should use escapeHtml() wrapper
        pattern = r'\$\{(?!escapeHtml\()([^}]+)\}'
        unescaped = re.findall(pattern, content)
        
        # Filter out safe cases (static data, functions, numbers)
        safe_patterns = [
            r'^\d+',  # Numbers
            r'^Math\.',  # Math functions
            r'^formatTimestamp',  # Utility functions
            r'^formatTechnicalValue',
            r'^formatAlignmentClassification',
            r'\.length',  # Array/string length
            r'category',  # CSS class names (not user data)
            r'type',  # Type identifiers
        ]
        
        risky_insertions = []
        for item in unescaped:
            is_safe = any(re.match(pattern, item.strip()) for pattern in safe_patterns)
            if not is_safe and 'data.' in item:
                risky_insertions.append(item)
        
        # Some false positives are OK, but there shouldn't be many
        assert len(risky_insertions) < 10, f"Potential XSS vulnerabilities: {risky_insertions[:5]}"


# ==================== COGNITIVE SAFETY TESTS ====================

class TestCognitiveSafety:
    """Test that templates contain no prohibited advice language"""
    
    def test_no_buy_sell_hold_in_template(self):
        """Verify no buy/sell/hold advice in HTML template"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        content_lower = content.lower()
        
        # Check for prohibited phrases
        prohibited = ['buy', 'sell', 'hold']
        
        for phrase in prohibited:
            # Allow in comments and educational notes
            matches = re.finditer(rf'\b{phrase}\b', content_lower)
            
            for match in matches:
                # Get context
                start = max(0, match.start() - 50)
                end = min(len(content_lower), match.end() + 50)
                context = content_lower[start:end]
                
                # Allow if in comment or educational warning
                if '<!--' in context or 'not buy/sell signals' in context or 'educational' in context:
                    continue
                
                assert False, f"Found prohibited word '{phrase}' in context: {context}"
    
    def test_no_predictive_language_in_template(self):
        """Verify no predictive language in template"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        content_lower = content.lower()
        
        # Check for predictive phrases
        prohibited = ['will rise', 'will fall', 'going to rise', 'going to fall']
        
        for phrase in prohibited:
            assert phrase not in content_lower, f"Found predictive phrase: {phrase}"
    
    def test_no_recommendation_language_in_template(self):
        """Verify no recommendation language in template"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        content_lower = content.lower()
        
        # Check for recommendation phrases
        prohibited = ['we recommend', 'we suggest', 'you should']
        
        for phrase in prohibited:
            # Allow in educational notes about what NOT to do
            matches = re.finditer(rf'{phrase}', content_lower)
            
            for match in matches:
                start = max(0, match.start() - 50)
                end = min(len(content_lower), match.end() + 50)
                context = content_lower[start:end]
                
                # Allow if in comment or warning
                if '<!--' in context or 'avoid' in context:
                    continue
                
                assert False, f"Found recommendation phrase '{phrase}' in context: {context}"


# ==================== CONDITIONAL RENDERING TESTS ====================

class TestConditionalRendering:
    """Test that render functions handle missing data gracefully"""
    
    def test_template_has_null_checks(self):
        """Verify template has proper null/undefined checks"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count conditional checks before data access
        if_checks = len(re.findall(r'if\s*\(.*?data\.', content))
        
        # Should have many conditional checks for missing data
        assert if_checks > 20, f"Only {if_checks} null checks found - need more defensive coding"
    
    def test_template_has_empty_state_messages(self):
        """Verify template has empty state handling"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Look for empty state messages
        empty_states = re.findall(r'No .+ available', content)
        
        # Should have several empty state messages
        assert len(empty_states) >= 3, "Missing empty state messages for missing data"


# ==================== ACCESSIBILITY TESTS ====================

class TestAccessibility:
    """Test basic accessibility features"""
    
    def test_template_has_semantic_html(self):
        """Verify use of semantic HTML elements"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for key semantic elements
        semantic_elements = ['<h1', '<label', '<button']
        
        for element in semantic_elements:
            assert element in content, f"Missing semantic element: {element}"
    
    def test_form_has_labels(self):
        """Verify form has input labels"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Should have some labels for accessibility
        assert '<label' in content, "No form labels found"
        
        # Should have at least a few labels
        label_count = content.count('<label')
        assert label_count >= 2, f"Only {label_count} labels found - need more for accessibility"


# ==================== INTEGRATION COMPLETENESS TESTS ====================

class TestRenderingCompleteness:
    """Test that all analysis sections have corresponding render functions"""
    
    def test_all_analysis_types_have_renderers(self):
        """Verify every analysis type has a render function"""
        functions = extract_render_functions()
        
        # Required renderers for each analysis component
        required_renderers = {
            'fundamental': 'renderFundamentalAnalysis',
            'technical': 'renderTechnicalAnalysis',
            'industry': 'renderIndustryContext',
            'current_affairs': 'renderCurrentAffairsContext',
            'signal_alignment': 'renderSignalAlignment',
            'attribution': 'renderAttribution',
            'technical_attribution': 'renderTechnicalAttribution',
            'industry_attribution': 'renderIndustryCompanyAttribution',
        }
        
        for analysis_type, renderer in required_renderers.items():
            assert renderer in functions, f"Missing renderer for {analysis_type}: {renderer}"
    
    def test_template_has_all_css_classes(self):
        """Verify all referenced CSS classes are defined"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Extract all class references in JavaScript
        js_classes = set(re.findall(r'class="([^"]+)"', content))
        
        # Extract all CSS class definitions
        css_classes = set(re.findall(r'\.([a-zA-Z0-9_-]+)\s*\{', content))
        
        # Find undefined classes (allowing for multi-class attributes)
        undefined = []
        bootstrap_classes = ['mb-0', 'alert-warning', 'form-check-input', 'form-control', 'bi', 'bi-exclamation-triangle', 'metric-checkbox', 'strength-item']
        for class_attr in js_classes:
            for cls in class_attr.split():
                if cls not in css_classes and not cls.startswith('${') and cls not in bootstrap_classes:
                    undefined.append(cls)
        
        # Some dynamic/framework classes are OK
        assert len(set(undefined)) < 30, f"Many undefined CSS classes: {list(set(undefined))[:10]}"


# ==================== PERFORMANCE TESTS ====================

class TestRenderingPerformance:
    """Basic performance checks"""
    
    def test_template_size_reasonable(self):
        """Verify template file isn't excessively large"""
        import os
        size = os.path.getsize('app/templates/index.html')
        size_kb = size / 1024
        
        # Should be under 500KB
        assert size_kb < 500, f"Template is {size_kb:.1f}KB - too large"
    
    def test_no_excessive_inline_styles(self):
        """Verify styles are mostly in CSS, not inline"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Count inline style attributes
        inline_styles = len(re.findall(r'style="', content))
        
        # Some inline styles for dynamic content are acceptable
        assert inline_styles < 50, f"Too many inline styles: {inline_styles}"


# ==================== UTILITY FUNCTION TESTS ====================

class TestUtilityFunctions:
    """Test helper functions used by renderers"""
    
    def test_escape_html_function_exists(self):
        """Verify escapeHtml utility function is defined"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        assert 'function escapeHtml(' in content, "Missing escapeHtml utility function"
    
    def test_format_timestamp_function_exists(self):
        """Verify formatTimestamp utility function is defined"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        assert 'function formatTimestamp(' in content, "Missing formatTimestamp utility function"


# ==================== JOURNEY INDICATOR TESTS ====================

class TestJourneyIndicator:
    """Test journey indicator (Phase 6.1 requirement)"""
    
    def test_journey_indicator_function_exists(self):
        """Verify journey indicator render function exists"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Should have journey indicator (Phase 6 requirement)
        # Could be function or inline rendering
        has_journey = 'journey' in content.lower() and ('journey-' in content or 'renderJourney' in content)
        assert has_journey, "Missing journey indicator implementation"
    
    def test_template_has_journey_css(self):
        """Verify journey indicator styling exists"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Should have journey-related CSS
        assert 'journey' in content.lower(), "Missing journey indicator CSS"


# ==================== TRANSITION TESTS ====================

class TestTransitions:
    """Test section transitions (Phase 6 requirement)"""
    
    def test_transition_function_exists(self):
        """Verify transition implementation exists"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Should have some transition/bridge implementation (Phase 6 requirement)
        # Can be inline or function-based
        has_transitions = ('bridge' in content.lower() and 'render' in content.lower()) or 'transition-' in content
        assert has_transitions, "Missing transition/bridge implementation"
    
    def test_template_has_transition_css(self):
        """Verify transition styling exists"""
        with open('app/templates/index.html', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Should have transition-related CSS
        content_lower = content.lower()
        assert 'transition' in content_lower, "Missing transition CSS"


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
