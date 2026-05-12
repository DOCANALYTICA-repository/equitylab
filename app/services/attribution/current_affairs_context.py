"""
EquityLab Current Affairs Context Engine

A service that provides relevant event context for stock analysis.
Helps users understand how to interpret news and events as context, not signals.

Sprint 4.3: Current Affairs Context Layer

Note: This is a simulated service with curated event examples.
In production, this would integrate with news APIs.
"""

import logging
from typing import Dict, List, Optional, Any
from datetime import datetime, timezone
from app.services.data.news_fetcher import get_news


# Configure logging
logger = logging.getLogger(__name__)


class CurrentAffairsContextEngine:
    """
    Service class for providing current affairs context for stock analysis.
    
    Classifies events by type and explains which analysis areas they affect,
    without making predictions or evaluating sentiment.
    """
    
    def __init__(self):
        """Initialize the CurrentAffairsContextEngine service."""
        logger.info("CurrentAffairsContextEngine service initialized")
    
    def get_current_context(self, ticker: str, sector: str = 'Unknown') -> Dict[str, Any]:
        """
        Get current affairs context for a ticker.
        
        Args:
            ticker: Stock ticker symbol (e.g., 'ITC.NS')
            sector: Sector name from industry analyzer
        
        Returns:
            Dict with categorized events and reflection questions
        """
        logger.info(f"Fetching current context for {ticker}")
        
        # Fetch news from API
        company_news = get_news(ticker)
        sector_news = get_news(sector) if sector and sector != 'Unknown' else []
        macro_news = get_news("global economy")

        # Format news into events
        company_events = self._format_articles(company_news, "Company")
        sector_events = self._format_articles(sector_news, "Sector")
        macro_events = self._format_articles(macro_news, "Macro")

        generated_at = datetime.now(timezone.utc).isoformat()

        # Generate reflection questions
        reflection_questions = self._generate_reflection_questions(
            company_events,
            sector_events,
            macro_events,
            sector
        )
        
        result = {
            'ticker': ticker,
            'sector': sector,
            'company_events': company_events,
            'sector_events': sector_events,
            'macro_events': macro_events,
            'reflection_questions': reflection_questions,
            'context_status': 'live',
            'source_label': 'NewsAPI.org',
            'freshness_note': 'Live news headlines from the last 30 days.',
            'generated_at': generated_at,
            'is_simulated': False,
            'educational_note': (
                'These events provide context for analysis—they are not buy/sell signals. '
                'Consider how each event might affect your assumptions about revenue, costs, '
                'or risks, without making specific forecasts.'
            )
        }
        
        logger.info(f"Context retrieved: {len(company_events)} company, "
                   f"{len(sector_events)} sector, {len(macro_events)} macro events")
        
        return result

    def _format_articles(self, articles: List[Dict], event_type: str) -> List[Dict]:
        """Formats articles from NewsAPI into the event structure."""
        events = []
        for article in articles:
            event = {
                'event_type': event_type,
                'headline': article.get('title'),
                'date': article.get('publishedAt'),
                'source': article.get('source', {}).get('name'),
                'url': article.get('url'),
                'context_note': article.get('description')
            }
            events.append(event)
        return events
    
    def _generate_reflection_questions(
        self,
        company_events: List[Dict],
        sector_events: List[Dict],
        macro_events: List[Dict],
        sector: str
    ) -> List[str]:
        """
        Generate reflection questions to guide thinking about events.
        
        Questions only—no answers or predictions.
        """
        questions = []
        
        # Company-level questions
        if company_events:
            questions.append(
                'How might recent company announcements affect the assumptions '
                'underlying your revenue or margin expectations?'
            )
            
            # Check for regulatory events
            if any('Regulatory' in e.get('event_type', '') for e in company_events):
                questions.append(
                    'What uncertainties do regulatory developments introduce to the '
                    'business model or operating environment?'
                )
        
        # Sector-level questions
        if sector_events:
            questions.append(
                f'Are recent {sector} sector developments affecting all players equally, '
                'or creating winners and losers?'
            )
            
            # Check for input cost events
            if any('Input Costs' in e.get('event_type', '') for e in sector_events):
                questions.append(
                    'How might commodity or input price changes affect the industry\'s '
                    'margin structure and competitive dynamics?'
                )
        
        # Macro questions
        if macro_events:
            questions.append(
                'How do current macroeconomic conditions align with or diverge from '
                'the assumptions in your financial analysis?'
            )
            
            # Check for currency events
            if any('Currency' in e.get('event_type', '') for e in macro_events):
                questions.append(
                    'Are you analyzing reported numbers or constant-currency figures? '
                    'How much of recent performance is currency-driven?'
                )
        
        # Always ask general question
        questions.append(
            'Which of these events changes your understanding of risk, and which '
            'provides context without changing your base case?'
        )
        
        return questions


# Convenience function for easy import
def get_current_affairs_context(ticker: str, sector: str = 'Unknown') -> Dict[str, Any]:
    """
    Get current affairs context for stock analysis.
    
    Args:
        ticker: Stock ticker symbol
        sector: Sector name from industry context
    
    Returns:
        Dict with categorized events and reflection questions
    """
    engine = CurrentAffairsContextEngine()
    return engine.get_current_context(ticker, sector)
