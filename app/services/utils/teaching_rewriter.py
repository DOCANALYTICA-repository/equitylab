"""
Phase 5: Teaching Rewriter Service
Controlled GenAI language transformation for educational clarity

HARD RULES:
- GenAI is rewrite-only (no new facts, opinions, or analytics)
- No advice, predictions, or recommendations
- No storage or memory
- Strict guardrail validation
- Fallback to original text on any violation
"""

import os
import logging
from typing import Optional, Dict

# Configure logging
logger = logging.getLogger(__name__)

# Prohibited phrases for guardrail validation
PROHIBITED_PHRASES = [
    'buy', 'sell', 'hold',
    'recommend', 'should', 'must',
    'expect', 'will likely', 'target',
    'advice', 'suggest',
    'definitely', 'certainly',
    'experts say', 'analysts believe',
    'outperform', 'underperform',
    'strong buy', 'strong sell',
    'rating', 'upgrade', 'downgrade'
]

# Predictive language patterns
PREDICTIVE_PATTERNS = [
    'will', 'going to', 'about to',
    'predict', 'forecast', 'expect',
    'likely to', 'should rise', 'should fall'
]

# Authoritative tone patterns
AUTHORITATIVE_PATTERNS = [
    'you should', 'you must', 'we recommend',
    'the best', 'the worst', 'clearly superior',
    'obviously', 'undoubtedly'
]


class TeachingRewriter:
    """
    GenAI-powered text rewriter for educational clarity.
    
    Responsibilities:
    - Accept explanatory text
    - Apply teaching-oriented rewrites
    - Validate output against guardrails
    - Fallback to original text on violations
    
    NOT responsible for:
    - Creating new insights
    - Adding opinions or advice
    - Analyzing data
    - Making predictions
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize teaching rewriter.
        
        Args:
            api_key: Optional API key (defaults to env var GENAI_API_KEY)
        """
        self.api_key = api_key or os.environ.get('GENAI_API_KEY')
        self.enabled = bool(self.api_key)
        
        if not self.enabled:
            logger.info("Teaching rewriter disabled (no API key)")
        else:
            logger.info("Teaching rewriter initialized")
            # Import only if enabled
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                logger.info("GenAI model configured successfully")
            except Exception as e:
                logger.error(f"Failed to configure GenAI: {e}")
                self.enabled = False
    
    def rewrite(
        self, 
        text: str, 
        mode: str = "simplify"
    ) -> str:
        """
        Rewrite text for educational clarity.
        
        Args:
            text: Original explanatory text
            mode: Rewrite mode (simplify, student_explain, analyst_think, bulletize)
        
        Returns:
            Rewritten text (or original if GenAI disabled/failed/violated)
        """
        # Immediate fallback if disabled
        if not self.enabled:
            return text
        
        # Validate mode
        valid_modes = ['simplify', 'student_explain', 'analyst_think', 'bulletize']
        if mode not in valid_modes:
            logger.warning(f"Invalid rewrite mode: {mode}, using original text")
            return text
        
        try:
            # Generate rewritten text
            rewritten = self._call_genai(text, mode)
            
            # Validate against guardrails
            if not self._validate_output(rewritten):
                logger.warning("Guardrail validation failed, using original text")
                return text
            
            # Success
            return rewritten
            
        except Exception as e:
            # Silent fallback on any error
            logger.error(f"GenAI rewrite failed: {e}")
            return text
    
    def _call_genai(self, text: str, mode: str) -> str:
        """
        Call GenAI API with strict system prompt.
        
        Args:
            text: Text to rewrite
            mode: Rewrite mode
        
        Returns:
            Rewritten text
        """
        # Build system prompt based on mode
        system_prompts = {
            'simplify': self._get_simplify_prompt(),
            'student_explain': self._get_student_explain_prompt(),
            'analyst_think': self._get_analyst_think_prompt(),
            'bulletize': self._get_bulletize_prompt()
        }
        
        system_prompt = system_prompts[mode]
        
        # Construct full prompt
        full_prompt = f"""{system_prompt}

Original text to rewrite:
{text}

Rewritten text:"""
        
        # Call GenAI
        response = self.model.generate_content(full_prompt)
        
        # Extract text
        if not response or not response.text:
            raise ValueError("Empty response from GenAI")
        
        return response.text.strip()
    
    def _get_simplify_prompt(self) -> str:
        """System prompt for 'simplify' mode."""
        return """You are a financial education assistant.
Your ONLY task is to rewrite the given text for clarity and simplicity.

STRICT RULES (ABSOLUTE):
- Do NOT add opinions, advice, predictions, or conclusions
- Do NOT introduce new facts or numbers
- Do NOT use words like: buy, sell, hold, recommend, should, must, expect, will likely, target
- Use neutral, educational language only
- Preserve the original meaning exactly
- If unsure, preserve the original wording

Make the text clearer and easier to understand, but change nothing else."""
    
    def _get_student_explain_prompt(self) -> str:
        """System prompt for 'student_explain' mode."""
        return """You are a financial education assistant.
Your ONLY task is to rewrite the given text to explain WHAT IT MEANS (not how it's calculated).

STRICT RULES (ABSOLUTE):
- Do NOT add opinions, advice, predictions, or conclusions
- Do NOT introduce new facts or numbers
- Do NOT use words like: buy, sell, hold, recommend, should, must, expect, will likely, target
- Use neutral, educational language only
- Explain the concept's significance, not the formula
- Prefer questions over statements when appropriate
- If unsure, preserve the original wording

Help a student understand what this means for analysis, but don't tell them what to do."""
    
    def _get_analyst_think_prompt(self) -> str:
        """System prompt for 'analyst_think' mode."""
        return """You are a financial education assistant.
Your ONLY task is to rewrite the given text to show how an analyst THINKS about this (as questions, not conclusions).

STRICT RULES (ABSOLUTE):
- Do NOT add opinions, advice, predictions, or conclusions
- Do NOT introduce new facts or numbers
- Do NOT use words like: buy, sell, hold, recommend, should, must, expect, will likely, target
- Frame as questions an analyst would ask, not answers
- Use neutral, interrogative language only
- Do NOT evaluate or judge the analysis
- If unsure, preserve the original wording

Show the analytical thinking process through questions, not conclusions."""
    
    def _get_bulletize_prompt(self) -> str:
        """System prompt for 'bulletize' mode."""
        return """You are a financial education assistant.
Your ONLY task is to convert the given text into clear bullet points.

STRICT RULES (ABSOLUTE):
- Do NOT add opinions, advice, predictions, or conclusions
- Do NOT introduce new facts or numbers
- Do NOT use words like: buy, sell, hold, recommend, should, must, expect, will likely, target
- Use neutral, educational language only
- Break dense text into scannable bullets
- Preserve all original meaning
- If unsure, preserve the original wording

Convert to bullets for readability, but change nothing else."""
    
    def _validate_output(self, text: str) -> bool:
        """
        Validate GenAI output against guardrails.
        
        Args:
            text: Text to validate
        
        Returns:
            True if valid, False if violations detected
        """
        if not text or len(text.strip()) == 0:
            logger.warning("Empty output from GenAI")
            return False
        
        text_lower = text.lower()
        
        # Check prohibited phrases
        for phrase in PROHIBITED_PHRASES:
            if phrase in text_lower:
                logger.warning(f"Prohibited phrase detected: {phrase}")
                return False
        
        # Check predictive patterns
        for pattern in PREDICTIVE_PATTERNS:
            if pattern in text_lower:
                logger.warning(f"Predictive language detected: {pattern}")
                return False
        
        # Check authoritative patterns
        for pattern in AUTHORITATIVE_PATTERNS:
            if pattern in text_lower:
                logger.warning(f"Authoritative tone detected: {pattern}")
                return False
        
        # Passed all checks
        return True


# Singleton instance
_rewriter_instance: Optional[TeachingRewriter] = None


def get_teaching_rewriter() -> TeachingRewriter:
    """
    Get singleton teaching rewriter instance.
    
    Returns:
        TeachingRewriter instance
    """
    global _rewriter_instance
    if _rewriter_instance is None:
        _rewriter_instance = TeachingRewriter()
    return _rewriter_instance


def rewrite_for_teaching(
    text: str, 
    mode: str = "simplify",
    enabled: bool = True
) -> str:
    """
    Convenience function to rewrite text for teaching.
    
    Args:
        text: Original text
        mode: Rewrite mode
        enabled: Whether to use GenAI (fallback to original if False)
    
    Returns:
        Rewritten text (or original if disabled/failed)
    """
    if not enabled:
        return text
    
    rewriter = get_teaching_rewriter()
    return rewriter.rewrite(text, mode)
