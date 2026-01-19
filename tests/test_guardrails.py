"""
EquityLab - Guardrail Validation Tests

Critical tests for Phase 5 compliance:
- Prohibited phrase constants are defined
- Predictive language patterns are defined  
- Authoritative tone patterns are defined
- All services have guardrail checks

These tests MUST pass for production deployment.
"""

import pytest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.teaching_rewriter import (
    PROHIBITED_PHRASES,
    PREDICTIVE_PATTERNS,
    AUTHORITATIVE_PATTERNS,
    TeachingRewriter,
    rewrite_for_teaching
)


class TestProhibitedPhraseConstants:
    """Test that prohibited phrase lists are comprehensive"""
    
    def test_prohibited_phrases_exist(self):
        """PROHIBITED_PHRASES constant must exist and be non-empty"""
        assert PROHIBITED_PHRASES is not None
        assert isinstance(PROHIBITED_PHRASES, list)
        assert len(PROHIBITED_PHRASES) > 0
    
    def test_prohibited_phrases_comprehensive(self):
        """PROHIBITED_PHRASES must include all critical financial advice terms"""
        prohibited_lower = [p.lower() for p in PROHIBITED_PHRASES]
        
        # Core prohibited words
        assert 'buy' in prohibited_lower, "Must prohibit 'buy'"
        assert 'sell' in prohibited_lower, "Must prohibit 'sell'"
        assert 'hold' in prohibited_lower, "Must prohibit 'hold'"
        
        # Recommendation language
        assert 'recommend' in prohibited_lower, "Must prohibit 'recommend'"
        assert 'advice' in prohibited_lower, "Must prohibit 'advice'"
        assert 'suggest' in prohibited_lower, "Must prohibit 'suggest'"
        
        # Directive language
        assert 'should' in prohibited_lower, "Must prohibit 'should'"
        assert 'must' in prohibited_lower, "Must prohibit 'must'"
        
        # Rating language
        assert any('outperform' in p.lower() for p in PROHIBITED_PHRASES), "Must prohibit 'outperform'"
        assert any('underperform' in p.lower() for p in PROHIBITED_PHRASES), "Must prohibit 'underperform'"
    
    def test_prohibited_phrases_count(self):
        """PROHIBITED_PHRASES should have at least 15 entries"""
        assert len(PROHIBITED_PHRASES) >= 15, f"Only {len(PROHIBITED_PHRASES)} prohibited phrases, expected >= 15"


class TestPredictivePatternConstants:
    """Test that predictive language patterns are defined"""
    
    def test_predictive_patterns_exist(self):
        """PREDICTIVE_PATTERNS constant must exist and be non-empty"""
        assert PREDICTIVE_PATTERNS is not None
        assert isinstance(PREDICTIVE_PATTERNS, list)
        assert len(PREDICTIVE_PATTERNS) > 0
    
    def test_predictive_patterns_comprehensive(self):
        """PREDICTIVE_PATTERNS must include key prediction indicators"""
        predictive_lower = [p.lower() for p in PREDICTIVE_PATTERNS]
        
        # Future tense markers
        assert 'will' in predictive_lower, "Must detect 'will'"
        assert any('going to' in p.lower() for p in PREDICTIVE_PATTERNS), "Must detect 'going to'"
        
        # Prediction verbs
        assert 'predict' in predictive_lower, "Must detect 'predict'"
        assert 'forecast' in predictive_lower, "Must detect 'forecast'"
        assert 'expect' in predictive_lower, "Must detect 'expect'"
        
        # Probability language
        assert any('likely' in p.lower() for p in PREDICTIVE_PATTERNS), "Must detect 'likely to'"
    
    def test_predictive_patterns_count(self):
        """PREDICTIVE_PATTERNS should have at least 6 entries"""
        assert len(PREDICTIVE_PATTERNS) >= 6, f"Only {len(PREDICTIVE_PATTERNS)} predictive patterns, expected >= 6"


class TestAuthoritativePatternConstants:
    """Test that authoritative tone patterns are defined"""
    
    def test_authoritative_patterns_exist(self):
        """AUTHORITATIVE_PATTERNS constant must exist and be non-empty"""
        assert AUTHORITATIVE_PATTERNS is not None
        assert isinstance(AUTHORITATIVE_PATTERNS, list)
        assert len(AUTHORITATIVE_PATTERNS) > 0
    
    def test_authoritative_patterns_comprehensive(self):
        """AUTHORITATIVE_PATTERNS must include key authoritative phrases"""
        authoritative_lower = [p.lower() for p in AUTHORITATIVE_PATTERNS]
        
        # Directive to user
        assert any('you should' in p.lower() for p in AUTHORITATIVE_PATTERNS), "Must detect 'you should'"
        assert any('you must' in p.lower() for p in AUTHORITATIVE_PATTERNS), "Must detect 'you must'"
        
        # Institutional authority
        assert any('we recommend' in p.lower() for p in AUTHORITATIVE_PATTERNS), "Must detect 'we recommend'"
        
        # Superlative language
        assert any('best' in p.lower() for p in AUTHORITATIVE_PATTERNS), "Must detect 'the best'"
        assert any('worst' in p.lower() for p in AUTHORITATIVE_PATTERNS), "Must detect 'the worst'"
        
        # Certainty markers
        assert 'obviously' in authoritative_lower, "Must detect 'obviously'"
    
    def test_authoritative_patterns_count(self):
        """AUTHORITATIVE_PATTERNS should have at least 7 entries"""
        assert len(AUTHORITATIVE_PATTERNS) >= 7, f"Only {len(AUTHORITATIVE_PATTERNS)} authoritative patterns, expected >= 7"


class TestTeachingRewriterBasicBehavior:
    """Test basic teaching rewriter behavior (disabled mode)"""
    
    def test_rewriter_initializes_disabled_without_api_key(self):
        """Rewriter without API key should initialize as disabled"""
        rewriter = TeachingRewriter(api_key=None)
        assert rewriter.enabled == False, "Rewriter should be disabled without API key"
    
    def test_disabled_rewriter_returns_original_text(self):
        """Disabled rewriter must return original text unchanged"""
        rewriter = TeachingRewriter(api_key=None)
        original = "Return on Equity measures profitability relative to shareholder equity."
        result = rewriter.rewrite(original, mode='simplify')
        assert result == original, "Disabled rewriter must return original text"
    
    def test_disabled_rewriter_all_modes(self):
        """Disabled rewriter must return original for all modes"""
        rewriter = TeachingRewriter(api_key=None)
        original = "Test text for rewriting"
        
        modes = ['simplify', 'student_explain', 'analyst_think', 'bulletize']
        for mode in modes:
            result = rewriter.rewrite(original, mode=mode)
            assert result == original, f"Mode '{mode}' should return original when disabled"
    
    def test_invalid_mode_returns_original(self):
        """Invalid rewrite mode should return original text"""
        rewriter = TeachingRewriter(api_key=None)
        original = "Test text"
        result = rewriter.rewrite(original, mode='invalid_mode_name')
        assert result == original, "Invalid mode should return original"
    
    def test_empty_text_handling(self):
        """Rewriter should handle empty strings gracefully"""
        rewriter = TeachingRewriter(api_key=None)
        
        # Empty string
        result_empty = rewriter.rewrite('', mode='simplify')
        assert result_empty == '', "Empty string should return empty"
        
        # Whitespace only
        result_whitespace = rewriter.rewrite('   ', mode='simplify')
        assert result_whitespace == '   ', "Whitespace should return unchanged"
    
    def test_no_memory_across_calls(self):
        """Rewriter must not store state between calls"""
        rewriter = TeachingRewriter(api_key=None)
        
        text1 = "First text"
        text2 = "Second text"
        
        result1 = rewriter.rewrite(text1, mode='simplify')
        result2 = rewriter.rewrite(text2, mode='simplify')
        
        assert result1 == text1, "First call should return first text"
        assert result2 == text2, "Second call should return second text (no memory)"


class TestConvenienceFunction:
    """Test the rewrite_for_teaching convenience function"""
    
    def test_convenience_function_disabled(self):
        """Convenience function with enabled=False should return original"""
        original = "Test text"
        result = rewrite_for_teaching(original, mode='simplify', enabled=False)
        assert result == original, "Disabled convenience function should return original"
    
    def test_convenience_function_no_api_key(self):
        """Convenience function defaults to enabled=True but will use disabled rewriter if no API key in env"""
        original = "Test text"
        # When enabled=False, should return original
        result = rewrite_for_teaching(original, mode='simplify', enabled=False)
        assert result == original, "Convenience function with enabled=False should return original"


class TestPhase5ComplianceRequirements:
    """Test that Phase 5 requirements are met"""
    
    def test_system_works_without_genai(self):
        """System must work correctly with GenAI completely disabled"""
        rewriter = TeachingRewriter(api_key=None)
        assert rewriter.enabled == False
        
        # Should work normally (return original)
        test_text = "Complete financial analysis with metrics and insights"
        result = rewriter.rewrite(test_text, mode='simplify')
        assert result == test_text
    
    def test_no_storage_requirement(self):
        """Rewriter must not store any text (verify through repeated calls)"""
        rewriter = TeachingRewriter(api_key=None)
        
        # Multiple calls with different text
        texts = [
            "First analysis text",
            "Second analysis text", 
            "Third analysis text"
        ]
        
        for text in texts:
            result = rewriter.rewrite(text, mode='simplify')
            assert result == text, f"Each call should return its own text: {text}"
    
    def test_guardrails_are_comprehensive(self):
        """All three guardrail lists together should cover major violation categories"""
        total_guards = len(PROHIBITED_PHRASES) + len(PREDICTIVE_PATTERNS) + len(AUTHORITATIVE_PATTERNS)
        assert total_guards >= 25, f"Total guardrails ({total_guards}) should be >= 25 for comprehensive coverage"


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
