"""
Quiz Generator Service
GenAI-powered quiz generation for educational assessment

RULES:
- Generate educational quizzes based on topic and difficulty
- Use context from user's recent analyses when available
- Generate 5 multiple-choice questions
- Include correct answer and explanations
- No advice or predictions, only educational content
"""

import os
import logging
import json
from typing import Optional, Dict, List

# Configure logging
logger = logging.getLogger(__name__)


class QuizGenerator:
    """
    GenAI-powered quiz generator for stock analysis education.
    
    Responsibilities:
    - Generate topic-specific quiz questions
    - Customize based on user's recent analyses
    - Provide clear explanations
    - Maintain educational tone
    """
    
    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize quiz generator.
        
        Args:
            api_key: Optional API key (defaults to env var GENAI_API_KEY)
        """
        self.api_key = api_key or os.environ.get('GENAI_API_KEY')
        self.enabled = bool(self.api_key)
        
        if not self.enabled:
            logger.info("Quiz generator disabled (no API key)")
        else:
            logger.info("Quiz generator initialized")
            try:
                import google.generativeai as genai
                genai.configure(api_key=self.api_key)
                self.model = genai.GenerativeModel('gemini-1.5-flash')
                logger.info("GenAI model configured successfully")
            except Exception as e:
                logger.error(f"Failed to configure GenAI: {e}")
                self.enabled = False
    
    def generate_quiz(
        self,
        topic: str,
        difficulty: str = 'beginner',
        context: Optional[Dict] = None
    ) -> List[Dict]:
        """
        Generate a quiz with 5 questions.
        
        Args:
            topic: Quiz topic (industry, fundamental, technical)
            difficulty: Difficulty level (beginner, intermediate)
            context: Optional context (recent analyses, ticker info)
        
        Returns:
            List of 5 questions with options, answer, and explanation
        """
        if not self.enabled:
            return self._get_fallback_quiz(topic)
        
        try:
            prompt = self._build_quiz_prompt(topic, difficulty, context)
            response = self.model.generate_content(prompt)
            
            # Parse JSON response
            quiz_data = json.loads(response.text)
            
            # Validate quiz structure
            if self._validate_quiz(quiz_data):
                return quiz_data['questions']
            else:
                logger.warning("Invalid quiz structure, using fallback")
                return self._get_fallback_quiz(topic)
                
        except Exception as e:
            logger.error(f"Quiz generation failed: {e}")
            return self._get_fallback_quiz(topic)
    
    def _build_quiz_prompt(
        self,
        topic: str,
        difficulty: str,
        context: Optional[Dict]
    ) -> str:
        """Build the GenAI prompt for quiz generation."""
        
        topic_descriptions = {
            'industry': 'Industry Analysis - sectors, cyclicality, competitive dynamics, regulatory environment',
            'fundamental': 'Fundamental Analysis - P/E ratio, ROIC, revenue growth, profit margins, debt levels',
            'technical': 'Technical Analysis - RSI, moving averages, support/resistance, volume patterns'
        }
        
        topic_desc = topic_descriptions.get(topic, topic)
        
        context_text = ""
        if context and context.get('recent_tickers'):
            tickers = ', '.join(context['recent_tickers'])
            context_text = f"\n\nThe user has recently analyzed: {tickers}. You may reference these companies in examples, but the questions should be generally applicable."
        
        prompt = f"""You are an educational quiz generator for stock market analysis education.

Generate a quiz with EXACTLY 5 multiple-choice questions on: {topic_desc}

Difficulty: {difficulty}
{context_text}

STRICT REQUIREMENTS:
1. Educational focus - no buy/sell recommendations
2. Test understanding of concepts, not predictions
3. Clear, concise questions
4. 4 options per question (A, B, C, D)
5. Include detailed explanation for the correct answer

Return ONLY valid JSON in this exact format:
{{
  "questions": [
    {{
      "question": "Clear, specific question text",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": 0,
      "explanation": "Why this is correct and educational insight"
    }}
  ]
}}

The correct_answer is the index (0-3) of the correct option.
Generate exactly 5 questions.
"""
        
        return prompt
    
    def _validate_quiz(self, quiz_data: Dict) -> bool:
        """Validate quiz structure and content."""
        try:
            if 'questions' not in quiz_data:
                return False
            
            questions = quiz_data['questions']
            if len(questions) != 5:
                return False
            
            for q in questions:
                # Check required fields
                if not all(key in q for key in ['question', 'options', 'correct_answer', 'explanation']):
                    return False
                
                # Check options count
                if len(q['options']) != 4:
                    return False
                
                # Check correct answer range
                if not (0 <= q['correct_answer'] <= 3):
                    return False
            
            return True
            
        except Exception as e:
            logger.error(f"Quiz validation error: {e}")
            return False
    
    def _get_fallback_quiz(self, topic: str) -> List[Dict]:
        """Provide fallback quizzes when GenAI is unavailable."""
        
        fallback_quizzes = {
            'industry': [
                {
                    'question': 'What does "cyclical industry" mean?',
                    'options': [
                        'An industry that operates in cycles of growth and decline',
                        'An industry that only produces bicycles',
                        'An industry with circular supply chains',
                        'An industry that recycles materials'
                    ],
                    'correct_answer': 0,
                    'explanation': 'A cyclical industry experiences revenue and profit fluctuations based on economic cycles. Examples include automotive and construction.'
                },
                {
                    'question': 'Which sector is typically considered defensive?',
                    'options': [
                        'Technology',
                        'Consumer Staples (food, household goods)',
                        'Real Estate',
                        'Energy'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Consumer staples are defensive because people buy essentials regardless of economic conditions, providing stable revenue.'
                },
                {
                    'question': 'What is a key characteristic of the IT services industry in India?',
                    'options': [
                        'High capital expenditure requirements',
                        'Dependence on export markets and currency rates',
                        'Government monopoly',
                        'Seasonal revenue patterns'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Indian IT services heavily depend on exports (especially to US/Europe), making them sensitive to currency fluctuations and global demand.'
                },
                {
                    'question': 'What does "market consolidation" in an industry indicate?',
                    'options': [
                        'New companies are entering rapidly',
                        'Larger companies are acquiring smaller competitors',
                        'The market is splitting into fragments',
                        'Government regulation is decreasing'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Market consolidation occurs when larger players acquire smaller ones, often leading to fewer but stronger competitors.'
                },
                {
                    'question': 'Why is understanding industry structure important for stock analysis?',
                    'options': [
                        'It determines the exact stock price',
                        'It helps assess competitive dynamics and profit potential',
                        'It predicts daily price movements',
                        'It eliminates investment risk'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Industry structure (competitive intensity, barriers to entry, supplier power) shapes how companies can generate and sustain profits.'
                }
            ],
            'fundamental': [
                {
                    'question': 'What does P/E ratio measure?',
                    'options': [
                        'Company debt levels',
                        'How much investors pay per rupee of earnings',
                        'Profit margin percentage',
                        'Revenue growth rate'
                    ],
                    'correct_answer': 1,
                    'explanation': 'P/E (Price-to-Earnings) ratio shows the price paid for each rupee of earnings. A P/E of 20 means investors pay ₹20 for every ₹1 of profit.'
                },
                {
                    'question': 'A high ROIC (Return on Invested Capital) indicates:',
                    'options': [
                        'The company has high debt',
                        'The company generates strong returns from its investments',
                        'The stock price is overvalued',
                        'The company pays high dividends'
                    ],
                    'correct_answer': 1,
                    'explanation': 'ROIC measures how efficiently a company generates profits from its capital. High ROIC (>15%) suggests effective capital deployment.'
                },
                {
                    'question': 'What is a healthy Debt-to-Equity ratio for most companies?',
                    'options': [
                        'Above 3.0',
                        'Below 1.0 for most industries',
                        'Exactly 0',
                        'Above 5.0'
                    ],
                    'correct_answer': 1,
                    'explanation': 'A D/E ratio below 1.0 is generally healthy, indicating the company has more equity than debt. Capital-intensive industries may have higher acceptable levels.'
                },
                {
                    'question': 'Consistent revenue growth over 3-5 years suggests:',
                    'options': [
                        'The stock price will definitely increase',
                        'Strong demand for the company\'s products/services',
                        'The company should be sold immediately',
                        'The company has no competition'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Consistent revenue growth indicates sustainable demand and effective business execution, though it doesn\'t guarantee future performance.'
                },
                {
                    'question': 'Why is profit margin important?',
                    'options': [
                        'It shows stock price trends',
                        'It indicates how much profit the company keeps per rupee of revenue',
                        'It predicts future stock splits',
                        'It determines dividend dates'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Profit margin (Net Profit / Revenue) shows profitability efficiency. Higher margins indicate better cost control and pricing power.'
                }
            ],
            'technical': [
                {
                    'question': 'What does RSI (Relative Strength Index) measure?',
                    'options': [
                        'Company revenue strength',
                        'Whether a stock is overbought or oversold',
                        'Debt ratio strength',
                        'Management quality'
                    ],
                    'correct_answer': 1,
                    'explanation': 'RSI measures momentum on a 0-100 scale. Above 70 suggests overbought, below 30 suggests oversold. It helps identify potential reversal points.'
                },
                {
                    'question': 'A "Golden Cross" in technical analysis occurs when:',
                    'options': [
                        'A company reports record profits',
                        'The 50-day moving average crosses above the 200-day moving average',
                        'Stock price reaches an all-time high',
                        'Trading volume doubles'
                    ],
                    'correct_answer': 1,
                    'explanation': 'A Golden Cross (50-day MA crossing above 200-day MA) is considered a bullish signal, suggesting potential upward momentum.'
                },
                {
                    'question': 'What is a "support level"?',
                    'options': [
                        'The company\'s customer service rating',
                        'A price point where buying interest typically prevents further decline',
                        'The minimum government-mandated stock price',
                        'The amount of debt a company can support'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Support is a price level where buyers typically step in, creating a floor that prevents further price decline. It\'s identified from historical patterns.'
                },
                {
                    'question': 'High trading volume combined with price increase suggests:',
                    'options': [
                        'The trend may be weak and short-lived',
                        'Strong conviction behind the price movement',
                        'Nothing meaningful',
                        'Immediate price reversal'
                    ],
                    'correct_answer': 1,
                    'explanation': 'High volume confirms price movements. Large volume with rising price indicates strong buying interest and trend sustainability.'
                },
                {
                    'question': 'What is the primary purpose of moving averages?',
                    'options': [
                        'To predict exact future prices',
                        'To smooth price data and identify trends',
                        'To calculate company earnings',
                        'To determine dividend payouts'
                    ],
                    'correct_answer': 1,
                    'explanation': 'Moving averages smooth out price fluctuations, making it easier to identify the underlying trend direction over time.'
                }
            ]
        }
        
        return fallback_quizzes.get(topic, fallback_quizzes['fundamental'])
