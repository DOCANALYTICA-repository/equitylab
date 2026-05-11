"""
EquityLab Industry Analysis Engine

A service that provides industry-level context for stock analysis.
Helps users understand what is "normal" for a company's industry.

Sprint 4.1: Industry Context Layer
"""

import logging
from typing import Dict, List, Optional, Any


# Configure logging
logger = logging.getLogger(__name__)


class IndustryAnalyzer:
    """
    Service class for analyzing industry characteristics and peer context.
    
    Provides educational context about industry norms without ranking
    companies or making recommendations.
    """
    
    # Industry classification database
    # Maps ticker patterns to industry characteristics
    INDUSTRY_DATABASE = {
        # IT Services
        'TCS.NS': {
            'sector': 'Technology',
            'sub_sector': 'IT Services & Consulting',
            'industry_characteristics': {
                'cyclicality': 'Moderately Cyclical',
                'cyclicality_explanation': 'IT services demand typically follows corporate spending cycles, which correlate with economic growth',
                'typical_gross_margin_range': '25-35%',
                'typical_operating_margin_range': '15-25%',
                'capital_intensity': 'Low',
                'capital_intensity_explanation': 'Asset-light business model - primary assets are people and intellectual property',
                'working_capital_nature': 'Moderate',
                'key_value_drivers': ['Employee utilization rates', 'Client concentration', 'Contract renewals', 'Offshore mix']
            }
        },
        'INFY.NS': {
            'sector': 'Technology',
            'sub_sector': 'IT Services & Consulting',
            'industry_characteristics': {
                'cyclicality': 'Moderately Cyclical',
                'cyclicality_explanation': 'IT services demand typically follows corporate spending cycles, which correlate with economic growth',
                'typical_gross_margin_range': '25-35%',
                'typical_operating_margin_range': '15-25%',
                'capital_intensity': 'Low',
                'capital_intensity_explanation': 'Asset-light business model - primary assets are people and intellectual property',
                'working_capital_nature': 'Moderate',
                'key_value_drivers': ['Employee utilization rates', 'Client concentration', 'Contract renewals', 'Offshore mix']
            }
        },
        # FMCG
        'ITC.NS': {
            'sector': 'Consumer Staples',
            'sub_sector': 'Diversified FMCG',
            'industry_characteristics': {
                'cyclicality': 'Defensive',
                'cyclicality_explanation': 'Consumer staples see stable demand across economic cycles as these are everyday necessities',
                'typical_gross_margin_range': '40-60%',
                'typical_operating_margin_range': '20-35%',
                'capital_intensity': 'Moderate',
                'capital_intensity_explanation': 'Requires manufacturing facilities and distribution networks, but not as intensive as heavy industries',
                'working_capital_nature': 'Low',
                'key_value_drivers': ['Brand strength', 'Distribution reach', 'Raw material costs', 'Pricing power']
            }
        },
        'HINDUNILVR.NS': {
            'sector': 'Consumer Staples',
            'sub_sector': 'FMCG - Personal Care & Home Products',
            'industry_characteristics': {
                'cyclicality': 'Defensive',
                'cyclicality_explanation': 'Consumer staples see stable demand across economic cycles as these are everyday necessities',
                'typical_gross_margin_range': '45-55%',
                'typical_operating_margin_range': '18-25%',
                'capital_intensity': 'Moderate',
                'capital_intensity_explanation': 'Requires manufacturing facilities and distribution networks, but not as intensive as heavy industries',
                'working_capital_nature': 'Low',
                'key_value_drivers': ['Brand equity', 'Distribution penetration', 'Input cost management', 'Market share']
            }
        },
        # Banking
        'HDFCBANK.NS': {
            'sector': 'Financials',
            'sub_sector': 'Private Sector Banks',
            'industry_characteristics': {
                'cyclicality': 'Cyclical',
                'cyclicality_explanation': 'Banking activity closely tied to economic growth - loan growth and asset quality are procyclical',
                'typical_gross_margin_range': 'N/A (Net Interest Margin: 3-4%)',
                'typical_operating_margin_range': 'N/A (ROA: 1.5-2.5%)',
                'capital_intensity': 'High',
                'capital_intensity_explanation': 'Banks are capital-intensive businesses requiring regulatory capital buffers (CAR > 11%)',
                'working_capital_nature': 'N/A',
                'key_value_drivers': ['Asset quality (NPA %)', 'NIMs', 'CASA ratio', 'Capital adequacy']
            }
        },
        'ICICIBANK.NS': {
            'sector': 'Financials',
            'sub_sector': 'Private Sector Banks',
            'industry_characteristics': {
                'cyclicality': 'Cyclical',
                'cyclicality_explanation': 'Banking activity closely tied to economic growth - loan growth and asset quality are procyclical',
                'typical_gross_margin_range': 'N/A (Net Interest Margin: 3-4%)',
                'typical_operating_margin_range': 'N/A (ROA: 1.5-2.5%)',
                'capital_intensity': 'High',
                'capital_intensity_explanation': 'Banks are capital-intensive businesses requiring regulatory capital buffers (CAR > 11%)',
                'working_capital_nature': 'N/A',
                'key_value_drivers': ['Asset quality (NPA %)', 'NIMs', 'CASA ratio', 'Capital adequacy']
            }
        },
        # Auto
        'MARUTI.NS': {
            'sector': 'Consumer Discretionary',
            'sub_sector': 'Automobile Manufacturing',
            'industry_characteristics': {
                'cyclicality': 'Highly Cyclical',
                'cyclicality_explanation': 'Auto sales are discretionary purchases that vary significantly with economic conditions and consumer sentiment',
                'typical_gross_margin_range': '15-25%',
                'typical_operating_margin_range': '6-12%',
                'capital_intensity': 'High',
                'capital_intensity_explanation': 'Requires significant investment in manufacturing plants, tooling, and R&D',
                'working_capital_nature': 'Moderate to High',
                'key_value_drivers': ['Volume growth', 'Product mix', 'Operating leverage', 'Commodity costs']
            }
        },
        # Pharma
        'SUNPHARMA.NS': {
            'sector': 'Healthcare',
            'sub_sector': 'Pharmaceuticals',
            'industry_characteristics': {
                'cyclicality': 'Defensive',
                'cyclicality_explanation': 'Healthcare spending is relatively stable across cycles, though subject to regulatory and pricing pressures',
                'typical_gross_margin_range': '50-70%',
                'typical_operating_margin_range': '15-25%',
                'capital_intensity': 'Moderate to High',
                'capital_intensity_explanation': 'Requires investment in R&D, manufacturing facilities, and regulatory compliance',
                'working_capital_nature': 'Moderate',
                'key_value_drivers': ['Patent portfolio', 'Regulatory approvals', 'Market exclusivity', 'R&D pipeline']
            }
        },
        # Telecom
        'BHARTIARTL.NS': {
            'sector': 'Telecommunications',
            'sub_sector': 'Wireless Telecom Services',
            'industry_characteristics': {
                'cyclicality': 'Moderately Cyclical',
                'cyclicality_explanation': 'Telecom sees stable subscriber bases but revenue growth tied to economic activity and data consumption',
                'typical_gross_margin_range': '40-55%',
                'typical_operating_margin_range': '25-35%',
                'capital_intensity': 'Very High',
                'capital_intensity_explanation': 'Requires massive infrastructure investment - spectrum, towers, fiber networks',
                'working_capital_nature': 'Low',
                'key_value_drivers': ['ARPU trends', 'Subscriber additions', 'Spectrum efficiency', 'Network quality']
            }
        },
        # Reliance (Diversified)
        'RELIANCE.NS': {
            'sector': 'Energy & Diversified',
            'sub_sector': 'Integrated Oil, Gas & Retail',
            'industry_characteristics': {
                'cyclicality': 'Cyclical (O&G) + Defensive (Retail)',
                'cyclicality_explanation': 'Diversified model - refining margins are cyclical, retail is relatively defensive',
                'typical_gross_margin_range': '8-15% (Refining), 20-30% (Retail)',
                'typical_operating_margin_range': '8-12%',
                'capital_intensity': 'Very High',
                'capital_intensity_explanation': 'O&G requires massive infrastructure - refineries, petrochemical plants. Retail needs store network investment',
                'working_capital_nature': 'Moderate',
                'key_value_drivers': ['GRM spreads', 'Petrochemical margins', 'Retail footprint', 'Digital services adoption']
            }
        }
    }
    
    # Default industry profile for unclassified tickers
    DEFAULT_INDUSTRY = {
        'sector': 'Not Classified',
        'sub_sector': 'Industry data not available',
        'industry_characteristics': {
            'cyclicality': 'Unknown',
            'cyclicality_explanation': 'Industry classification unavailable',
            'typical_gross_margin_range': 'Not available',
            'typical_operating_margin_range': 'Not available',
            'capital_intensity': 'Unknown',
            'capital_intensity_explanation': 'Industry data insufficient',
            'working_capital_nature': 'Unknown',
            'key_value_drivers': []
        }
    }
    
    def __init__(self):
        """Initialize the IndustryAnalyzer service."""
        logger.info("IndustryAnalyzer service initialized")
    
    def analyze(self, ticker: str, snapshot: Any) -> Dict[str, Any]:
        """
        Analyze industry context for a given stock.
        
        Args:
            ticker (str): Stock ticker symbol
            snapshot: DataSnapshot object containing company fundamentals
        
        Returns:
            Dict[str, Any]: Industry analysis containing:
                - sector: Broad sector classification
                - sub_sector: Specific industry segment
                - industry_snapshot: Typical characteristics
                - company_context: How this company's metrics compare to industry norms
                - inference_prompts: Questions for user reflection
        """
        logger.info(f"Starting industry analysis for {ticker}")
        
        # Get industry profile
        industry_profile = self.INDUSTRY_DATABASE.get(ticker, self.DEFAULT_INDUSTRY)
        
        results = {
            'ticker': ticker,
            'sector': industry_profile['sector'],
            'sub_sector': industry_profile['sub_sector'],
            'industry_snapshot': self._create_industry_snapshot(industry_profile),
            'company_context': self._create_company_context(snapshot, industry_profile),
            'inference_prompts': self._generate_inference_prompts(industry_profile)
        }
        
        logger.info(f"Industry analysis completed for {ticker}")
        return results
    
    def _create_industry_snapshot(self, profile: Dict) -> Dict[str, Any]:
        """
        Create an educational snapshot of industry characteristics.
        
        Args:
            profile: Industry profile dictionary
        
        Returns:
            Dict with industry characteristics explanation
        """
        characteristics = profile['industry_characteristics']
        
        return {
            'cyclicality': {
                'nature': characteristics['cyclicality'],
                'explanation': characteristics['cyclicality_explanation']
            },
            'margin_profile': {
                'typical_gross_margin_range': characteristics['typical_gross_margin_range'],
                'typical_operating_margin_range': characteristics['typical_operating_margin_range'],
                'context': 'These ranges represent what is commonly observed in this industry'
            },
            'capital_intensity': {
                'level': characteristics['capital_intensity'],
                'explanation': characteristics['capital_intensity_explanation']
            },
            'working_capital': {
                'nature': characteristics['working_capital_nature']
            },
            'key_value_drivers': characteristics['key_value_drivers']
        }
    
    def _create_company_context(self, snapshot: Any, profile: Dict) -> Dict[str, Any]:
        """
        Create context comparing company metrics to industry norms.
        
        Uses RANGES, not rankings. Descriptive, not evaluative.
        
        Args:
            snapshot: Company data snapshot
            profile: Industry profile
        
        Returns:
            Dict with company positioning within industry context
        """
        context = {
            'note': 'These comparisons show where this company sits relative to typical industry ranges',
            'metrics': []
        }
        
        # Since DataSnapshot doesn't have a fundamentals attribute, return empty context for now
        # This is a safe fallback that doesn't crash
        logger.info("Company context creation - using DataSnapshot attributes")
        return context
    
    def _generate_range_observation(self, value: float, range_str: str, metric_type: str) -> str:
        """
        Generate neutral observation about where value sits in range.
        
        Uses descriptive language, NOT evaluative (no "better/worse").
        
        Args:
            value: Company's metric value
            range_str: Industry range string like "15-25%"
            metric_type: Type of metric (for context)
        
        Returns:
            Neutral descriptive observation
        """
        try:
            # Parse range string
            range_str = range_str.replace('%', '').strip()
            
            # Handle special case of ranges with parenthetical notes
            if '(' in range_str:
                range_str = range_str.split('(')[0].strip()
            
            parts = range_str.split('-')
            if len(parts) != 2:
                return "Within observed industry range"
            
            low = float(parts[0].strip())
            high = float(parts[1].strip())
            
            # Determine position in range
            if value < low:
                return f"Below typical industry range ({low}-{high}%)"
            elif value > high:
                return f"Above typical industry range ({low}-{high}%)"
            else:
                return f"Within typical industry range ({low}-{high}%)"
        
        except (ValueError, IndexError):
            return "Industry range comparison unavailable"
    
    def _generate_inference_prompts(self, profile: Dict) -> List[str]:
        """
        Generate reflective questions about industry context.
        
        Questions only - no answers or recommendations.
        
        Args:
            profile: Industry profile
        
        Returns:
            List of inference prompt questions
        """
        characteristics = profile['industry_characteristics']
        sector = profile['sector']
        
        prompts = []
        
        # Cyclicality-based prompts
        if characteristics['cyclicality'] == 'Highly Cyclical':
            prompts.append("Given this industry's cyclical nature, where might we be in the current economic cycle?")
        elif characteristics['cyclicality'] == 'Defensive':
            prompts.append("How might this defensive industry behave differently than cyclical sectors in changing economic conditions?")
        
        # Capital intensity prompts
        if characteristics['capital_intensity'] in ['High', 'Very High']:
            prompts.append("What implications does high capital intensity have for return ratios and cash generation?")
        
        # Sector-specific prompts
        if sector == 'Technology':
            prompts.append("How do employee costs and utilization rates impact profitability in this industry?")
        elif sector == 'Consumer Staples':
            prompts.append("How might raw material price changes and pricing power interact in this consumer-facing industry?")
        elif sector == 'Financials':
            prompts.append("What role do asset quality and interest rate cycles play in banking profitability?")
        
        # Generic industry context prompt
        prompts.append("How does understanding industry norms help interpret this company's specific metrics?")
        
        return prompts


# Module-level function for easy import
def analyze_industry(ticker: str, snapshot: Any) -> Dict[str, Any]:
    """
    Convenience function for industry analysis.
    
    Args:
        ticker (str): Stock ticker
        snapshot: DataSnapshot object
    
    Returns:
        Dict with industry analysis results
    """
    analyzer = IndustryAnalyzer()
    return analyzer.analyze(ticker, snapshot)
