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
from datetime import datetime, timedelta, timezone


# Configure logging
logger = logging.getLogger(__name__)


class CurrentAffairsContextEngine:
    """
    Service class for providing current affairs context for stock analysis.
    
    Classifies events by type and explains which analysis areas they affect,
    without making predictions or evaluating sentiment.
    """
    
    # Simulated event database (in production, this would come from news APIs)
    # Events are sector/company-specific for educational purposes
    EVENT_DATABASE = {
        # IT Services
        'TCS.NS': {
            'company_events': [
                {
                    'event_type': 'Company - Strategic',
                    'headline': 'TCS announces new AI/ML center of excellence',
                    'date': '2026-01-10',
                    'affected_areas': ['Revenue (future pipeline)', 'Competitive positioning', 'Margin profile (investment phase)'],
                    'context_note': 'Strategic investments typically affect near-term margins but may expand addressable market'
                },
                {
                    'event_type': 'Company - Operational',
                    'headline': 'TCS reports record employee attrition in Q3',
                    'date': '2026-01-05',
                    'affected_areas': ['Operating costs (recruitment/training)', 'Project delivery timelines', 'Margin assumptions'],
                    'context_note': 'Attrition trends affect cost structure and operational stability in services businesses'
                }
            ],
            'sector_events': [
                {
                    'event_type': 'Sector - Demand',
                    'headline': 'Global IT spending forecast revised downward by Gartner',
                    'date': '2026-01-08',
                    'affected_areas': ['Revenue growth assumptions', 'Deal pipeline visibility', 'Industry cyclicality context'],
                    'context_note': 'Macro spending trends provide context for understanding sector-wide growth expectations'
                }
            ],
            'macro_events': [
                {
                    'event_type': 'Macro - Currency',
                    'headline': 'US Dollar strengthens against INR by 3% in January',
                    'date': '2026-01-15',
                    'affected_areas': ['Revenue translation (USD earnings)', 'Margin impact (hedging costs)', 'Reported vs. constant currency growth'],
                    'context_note': 'Currency movements affect reported financials for export-oriented companies'
                }
            ]
        },
        'INFY.NS': {
            'company_events': [
                {
                    'event_type': 'Company - Strategic',
                    'headline': 'Infosys announces major cloud partnership with Google',
                    'date': '2026-01-12',
                    'affected_areas': ['Revenue pipeline', 'Service portfolio', 'Competitive moat'],
                    'context_note': 'Partnerships can expand service offerings and create differentiation'
                }
            ],
            'sector_events': [
                {
                    'event_type': 'Sector - Demand',
                    'headline': 'Global IT spending forecast revised downward by Gartner',
                    'date': '2026-01-08',
                    'affected_areas': ['Revenue growth assumptions', 'Deal pipeline visibility', 'Industry cyclicality context'],
                    'context_note': 'Macro spending trends provide context for understanding sector-wide growth expectations'
                }
            ],
            'macro_events': [
                {
                    'event_type': 'Macro - Currency',
                    'headline': 'US Dollar strengthens against INR by 3% in January',
                    'date': '2026-01-15',
                    'affected_areas': ['Revenue translation (USD earnings)', 'Margin impact (hedging costs)', 'Reported vs. constant currency growth'],
                    'context_note': 'Currency movements affect reported financials for export-oriented companies'
                }
            ]
        },
        # Consumer Staples
        'ITC.NS': {
            'company_events': [
                {
                    'event_type': 'Company - Regulatory',
                    'headline': 'ITC launches new premium cigarette variants',
                    'date': '2026-01-14',
                    'affected_areas': ['Revenue mix', 'Pricing power', 'Regulatory risk exposure'],
                    'context_note': 'Product mix shifts affect margin profiles and competitive dynamics'
                }
            ],
            'sector_events': [
                {
                    'event_type': 'Sector - Regulatory',
                    'headline': 'Government considers GST increase on tobacco products',
                    'date': '2026-01-06',
                    'affected_areas': ['Revenue visibility', 'Pricing strategy assumptions', 'Volume risk'],
                    'context_note': 'Regulatory changes create uncertainty around pricing and volume dynamics'
                },
                {
                    'event_type': 'Sector - Input Costs',
                    'headline': 'Palm oil prices surge 15% due to supply constraints',
                    'date': '2026-01-11',
                    'affected_areas': ['Gross margins (input costs)', 'Pricing decisions', 'Working capital requirements'],
                    'context_note': 'Commodity price movements affect margin assumptions for FMCG companies'
                }
            ],
            'macro_events': [
                {
                    'event_type': 'Macro - Economic',
                    'headline': 'Rural wage growth slows to 3-year low',
                    'date': '2026-01-09',
                    'affected_areas': ['Demand patterns (rural markets)', 'Volume growth assumptions', 'Product mix'],
                    'context_note': 'Rural income trends affect consumption patterns for mass-market products'
                }
            ]
        },
        'HINDUNILVR.NS': {
            'company_events': [
                {
                    'event_type': 'Company - Strategic',
                    'headline': 'HUL announces Rs 1000 crore investment in digital commerce',
                    'date': '2026-01-13',
                    'affected_areas': ['Operating expenses (near-term)', 'Distribution strategy', 'Revenue growth drivers'],
                    'context_note': 'Digital transformation investments affect cost structure before revenue benefits materialize'
                }
            ],
            'sector_events': [
                {
                    'event_type': 'Sector - Input Costs',
                    'headline': 'Palm oil prices surge 15% due to supply constraints',
                    'date': '2026-01-11',
                    'affected_areas': ['Gross margins (input costs)', 'Pricing decisions', 'Working capital requirements'],
                    'context_note': 'Commodity price movements affect margin assumptions for FMCG companies'
                }
            ],
            'macro_events': [
                {
                    'event_type': 'Macro - Economic',
                    'headline': 'Rural wage growth slows to 3-year low',
                    'date': '2026-01-09',
                    'affected_areas': ['Demand patterns (rural markets)', 'Volume growth assumptions', 'Product mix'],
                    'context_note': 'Rural income trends affect consumption patterns for mass-market products'
                }
            ]
        },
        # Banking
        'HDFCBANK.NS': {
            'company_events': [
                {
                    'event_type': 'Company - Regulatory',
                    'headline': 'HDFC Bank receives RBI approval for new branches',
                    'date': '2026-01-07',
                    'affected_areas': ['Distribution expansion', 'Operating costs (branch setup)', 'CASA deposit growth potential'],
                    'context_note': 'Branch expansion affects both growth trajectory and cost structure'
                }
            ],
            'sector_events': [
                {
                    'event_type': 'Sector - Regulatory',
                    'headline': 'RBI maintains repo rate at 6.5% in January policy',
                    'date': '2026-01-10',
                    'affected_areas': ['Net Interest Margins', 'Loan growth assumptions', 'Deposit competition'],
                    'context_note': 'Interest rate policy affects lending/deposit pricing and competitive dynamics'
                },
                {
                    'event_type': 'Sector - Credit Quality',
                    'headline': 'Banking sector NPAs decline to 5-year low',
                    'date': '2026-01-12',
                    'affected_areas': ['Asset quality trends', 'Provisioning requirements', 'Risk assumptions'],
                    'context_note': 'Sector-wide asset quality trends provide context for individual bank performance'
                }
            ],
            'macro_events': [
                {
                    'event_type': 'Macro - Economic',
                    'headline': 'India GDP growth forecast lowered to 6.5% for FY26',
                    'date': '2026-01-08',
                    'affected_areas': ['Loan demand', 'Credit costs', 'Economic cycle positioning'],
                    'context_note': 'GDP growth affects credit demand and asset quality across banking sector'
                }
            ]
        },
        'ICICIBANK.NS': {
            'company_events': [
                {
                    'event_type': 'Company - Strategic',
                    'headline': 'ICICI Bank launches UPI-based international remittance service',
                    'date': '2026-01-14',
                    'affected_areas': ['Fee income streams', 'Digital banking competitiveness', 'Customer acquisition'],
                    'context_note': 'Digital product launches affect non-interest revenue and customer stickiness'
                }
            ],
            'sector_events': [
                {
                    'event_type': 'Sector - Regulatory',
                    'headline': 'RBI maintains repo rate at 6.5% in January policy',
                    'date': '2026-01-10',
                    'affected_areas': ['Net Interest Margins', 'Loan growth assumptions', 'Deposit competition'],
                    'context_note': 'Interest rate policy affects lending/deposit pricing and competitive dynamics'
                },
                {
                    'event_type': 'Sector - Credit Quality',
                    'headline': 'Banking sector NPAs decline to 5-year low',
                    'date': '2026-01-12',
                    'affected_areas': ['Asset quality trends', 'Provisioning requirements', 'Risk assumptions'],
                    'context_note': 'Sector-wide asset quality trends provide context for individual bank performance'
                }
            ],
            'macro_events': [
                {
                    'event_type': 'Macro - Economic',
                    'headline': 'India GDP growth forecast lowered to 6.5% for FY26',
                    'date': '2026-01-08',
                    'affected_areas': ['Loan demand', 'Credit costs', 'Economic cycle positioning'],
                    'context_note': 'GDP growth affects credit demand and asset quality across banking sector'
                }
            ]
        },
        # Default for other tickers
        'DEFAULT': {
            'macro_events': [
                {
                    'event_type': 'Macro - Economic',
                    'headline': 'India GDP growth forecast revised to 6.5% for FY26',
                    'date': '2026-01-08',
                    'affected_areas': ['Overall demand environment', 'Economic cycle context', 'Growth assumptions'],
                    'context_note': 'Macro growth trends provide context for understanding company performance'
                },
                {
                    'event_type': 'Macro - Policy',
                    'headline': 'RBI maintains accommodative monetary policy stance',
                    'date': '2026-01-10',
                    'affected_areas': ['Interest rate environment', 'Borrowing costs', 'Liquidity conditions'],
                    'context_note': 'Monetary policy affects financial conditions across all sectors'
                }
            ]
        }
    }
    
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
        
        # Get events for this ticker (or defaults)
        events = self.EVENT_DATABASE.get(ticker, self.EVENT_DATABASE.get('DEFAULT', {}))
        
        # Categorize events
        company_events = events.get('company_events', [])
        sector_events = events.get('sector_events', [])
        macro_events = events.get('macro_events', [])
        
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
            'context_status': 'simulated',
            'source_label': 'Curated educational context',
            'freshness_note': (
                'This is a simulated context layer with curated examples. '
                'Verify against live news before treating it as current context.'
            ),
            'generated_at': generated_at,
            'is_simulated': True,
            'educational_note': (
                'These events provide context for analysis—they are not buy/sell signals. '
                'Consider how each event might affect your assumptions about revenue, costs, '
                'or risks, without making specific forecasts.'
            )
        }
        
        logger.info(f"Context retrieved: {len(company_events)} company, "
                   f"{len(sector_events)} sector, {len(macro_events)} macro events")
        
        return result
    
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
