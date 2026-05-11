"""
EquityLab Industry vs Company Attribution Engine

A service that classifies metric performance as industry-aligned vs company-specific.
Helps users understand what is driven by industry norms vs unique company factors.

Sprint 4.2: Industry vs Company Attribution
"""

import logging
from typing import Dict, List, Optional, Any


# Configure logging
logger = logging.getLogger(__name__)


class IndustryCompanyAttributor:
    """
    Service class for attributing metric performance to industry vs company factors.
    
    Classifies fundamental signals as:
    - Industry-aligned: Performance consistent with industry norms
    - Company-specific: Performance diverges from industry norms
    
    Does NOT judge which is better - simply clarifies the source of signals.
    """
    
    def __init__(self):
        """Initialize the IndustryCompanyAttributor service."""
        logger.info("IndustryCompanyAttributor service initialized")
    
    def classify_attribution(
        self,
        fundamental_results: Dict[str, Any],
        industry_context: Dict[str, Any],
        snapshot: Any
    ) -> Dict[str, Any]:
        """
        Classify each fundamental metric as industry-aligned or company-specific.
        
        Args:
            fundamental_results: Output from FundamentalAnalyzer with metric_results
            industry_context: Output from IndustryAnalyzer with industry ranges
            snapshot: DataSnapshot with company metrics
        
        Returns:
            Dict with classified metrics and explanations
        """
        logger.info("Starting industry vs company attribution classification")
        
        ticker = fundamental_results.get('ticker', 'Unknown')
        company_name = fundamental_results.get('company_name', 'this company')
        metric_results = fundamental_results.get('metric_results', [])
        
        if not metric_results:
            logger.warning("No metrics available for attribution")
            return self._create_empty_attribution(ticker, company_name)
        
        # Get industry characteristics for comparison
        industry_chars = industry_context.get('industry_snapshot', {})
        company_context = industry_context.get('company_context', {})
        
        # If no industry data, mark all as company-specific (no comparison possible)
        if not industry_chars:
            logger.info("No industry context available - marking all as company-specific")
            return self._mark_all_company_specific(ticker, company_name, metric_results)
        
        # Classify each metric
        classified_metrics = []
        for metric in metric_results:
            classification = self._classify_metric(
                metric,
                industry_chars,
                company_context,
                snapshot
            )
            classified_metrics.append(classification)
        
        # Separate into categories
        industry_aligned = [m for m in classified_metrics if m.get('attribution_type') == 'industry-aligned']
        company_specific = [m for m in classified_metrics if m.get('attribution_type') == 'company-specific']
        
        # Generate summary
        summary = self._generate_summary(
            company_name,
            industry_context.get('sector', 'Unknown'),
            industry_aligned,
            company_specific
        )
        
        result = {
            'ticker': ticker,
            'company_name': company_name,
            'sector': industry_context.get('sector', 'Unknown'),
            'industry_aligned_signals': industry_aligned,
            'company_specific_signals': company_specific,
            'attribution_summary': summary
        }
        
        logger.info(f"Attribution classification complete: {len(industry_aligned)} industry-aligned, "
                   f"{len(company_specific)} company-specific")
        
        return result
    
    def _classify_metric(
        self,
        metric: Dict[str, Any],
        industry_chars: Dict[str, Any],
        company_context: Dict[str, Any],
        snapshot: Any
    ) -> Dict[str, Any]:
        """
        Classify a single metric as industry-aligned or company-specific.
        
        Logic:
        - Check if metric is a margin metric (gross, operating, net)
        - Compare to industry typical ranges
        - If within range → industry-aligned
        - If outside range → company-specific
        - If no industry range exists → company-specific (can't compare)
        """
        metric_name = metric.get('metric_name', '')
        computed_value = metric.get('computed_value')
        
        # Default to company-specific if no value
        if computed_value is None:
            return {
                **metric,
                'attribution_type': 'company-specific',
                'attribution_explanation': 'Metric unavailable - cannot compare to industry norms'
            }
        
        # Check for margin metrics
        attribution_type, explanation = self._determine_attribution(
            metric_name,
            computed_value,
            industry_chars,
            company_context,
            snapshot
        )
        
        return {
            **metric,
            'attribution_type': attribution_type,
            'attribution_explanation': explanation
        }
    
    def _determine_attribution(
        self,
        metric_name: str,
        computed_value: float,
        industry_chars: Dict[str, Any],
        company_context: Dict[str, Any],
        snapshot: Any
    ) -> tuple:
        """
        Determine if metric is industry-aligned or company-specific.
        
        Returns:
            Tuple of (attribution_type, explanation)
        """
        # Extract margin profile from industry characteristics
        margin_profile = industry_chars.get('margin_profile', {})
        
        # Map metric names to industry ranges
        metric_mapping = {
            'Gross Profit Margin': {
                'range_key': 'typical_gross_margin_range',
                'snapshot_attr': 'gross_profit_margin'
            },
            'Operating Margin': {
                'range_key': 'typical_operating_margin_range',
                'snapshot_attr': 'operating_margin'
            },
            'Net Profit Margin': {
                'range_key': 'typical_net_margin_range',
                'snapshot_attr': 'net_profit_margin'
            }
        }
        
        # Check if this metric can be compared to industry
        if metric_name not in metric_mapping:
            # Non-margin metrics are company-specific by default
            # (ROE, revenue growth, etc. are more company-specific)
            return self._classify_non_margin_metric(metric_name, computed_value, snapshot)
        
        # Get the industry range for this metric
        mapping = metric_mapping[metric_name]
        range_str = margin_profile.get(mapping['range_key'])
        
        if not range_str:
            return (
                'company-specific',
                f'No industry benchmark available for {metric_name}'
            )
        
        # Get actual company value from snapshot
        company_value = getattr(snapshot, mapping['snapshot_attr'], None)
        
        if company_value is None:
            return (
                'company-specific',
                'Metric unavailable - cannot compare to industry norms'
            )
        
        # Parse range and compare
        is_within_range, range_min, range_max = self._parse_and_compare_range(
            company_value,
            range_str
        )
        
        if is_within_range:
            return (
                'industry-aligned',
                f'{metric_name} of {company_value:.1f}% is within typical industry range ({range_str}), '
                f'suggesting this performance is characteristic of the sector'
            )
        elif company_value < range_min:
            return (
                'company-specific',
                f'{metric_name} of {company_value:.1f}% is below typical industry range ({range_str}), '
                f'suggesting company-specific factors are at play'
            )
        else:  # company_value > range_max
            return (
                'company-specific',
                f'{metric_name} of {company_value:.1f}% is above typical industry range ({range_str}), '
                f'suggesting company-specific factors are at play'
            )
    
    def _classify_non_margin_metric(
        self,
        metric_name: str,
        computed_value: float,
        snapshot: Any
    ) -> tuple:
        """
        Classify non-margin metrics (ROE, Revenue Growth, Debt-to-Equity, etc.).
        
        These are generally more company-specific as they reflect:
        - Company strategy (growth vs profitability)
        - Capital structure choices
        - Operational efficiency
        """
        # Revenue growth is company-specific (driven by market share, product launches, etc.)
        if 'revenue growth' in metric_name.lower():
            return (
                'company-specific',
                'Revenue growth reflects company-specific factors like market share gains, '
                'new product launches, and competitive positioning'
            )
        
        # ROE is company-specific (reflects capital structure and profitability choices)
        if 'roe' in metric_name.lower() or 'return on equity' in metric_name.lower():
            return (
                'company-specific',
                'ROE reflects company-specific capital structure and operational efficiency, '
                'not just industry norms'
            )
        
        # ROA is company-specific
        if 'roa' in metric_name.lower() or 'return on assets' in metric_name.lower():
            return (
                'company-specific',
                'ROA reflects company-specific asset utilization and efficiency'
            )
        
        # Debt-to-Equity is company-specific (capital structure choice)
        if 'debt' in metric_name.lower():
            return (
                'company-specific',
                'Capital structure choices are company-specific decisions, '
                'not industry-determined'
            )
        
        # Free Cash Flow is company-specific
        if 'cash flow' in metric_name.lower():
            return (
                'company-specific',
                'Cash flow generation reflects company-specific operational efficiency '
                'and capital allocation'
            )
        
        # Default: company-specific
        return (
            'company-specific',
            f'{metric_name} is driven by company-specific factors and operational choices'
        )
    
    def _parse_and_compare_range(
        self,
        value: float,
        range_str: str
    ) -> tuple:
        """
        Parse industry range string and check if value is within range.
        
        Args:
            value: Company metric value (e.g., 52.3 for 52.3%)
            range_str: Industry range (e.g., "40-60%" or "40-60")
        
        Returns:
            Tuple of (is_within_range, range_min, range_max)
        """
        try:
            # Remove % if present
            range_str = range_str.replace('%', '').strip()
            
            # Split on hyphen
            parts = range_str.split('-')
            if len(parts) != 2:
                return (False, 0, 0)  # Can't parse
            
            range_min = float(parts[0].strip())
            range_max = float(parts[1].strip())
            
            is_within = range_min <= value <= range_max
            
            return (is_within, range_min, range_max)
        
        except (ValueError, AttributeError):
            logger.warning(f"Could not parse range string: {range_str}")
            return (False, 0, 0)
    
    def _generate_summary(
        self,
        company_name: str,
        sector: str,
        industry_aligned: List[Dict],
        company_specific: List[Dict]
    ) -> str:
        """
        Generate a summary paragraph explaining the attribution split.
        
        Educational tone, no judgment about which is "better".
        """
        total_metrics = len(industry_aligned) + len(company_specific)
        
        if total_metrics == 0:
            return f"No metrics available for attribution analysis for {company_name}."
        
        industry_count = len(industry_aligned)
        company_count = len(company_specific)
        
        # Build summary
        summary_parts = []
        
        # Opening context
        summary_parts.append(
            f"Attribution analysis for {company_name} ({sector}) shows "
            f"{industry_count} industry-aligned signal{'s' if industry_count != 1 else ''} and "
            f"{company_count} company-specific signal{'s' if company_count != 1 else ''}."
        )
        
        # Explain industry-aligned signals
        if industry_count > 0:
            industry_metrics = [m.get('metric_name') for m in industry_aligned[:2]]  # Top 2
            industry_list = ', '.join(industry_metrics)
            summary_parts.append(
                f"Industry-aligned signals ({industry_list}{'...' if industry_count > 2 else ''}) "
                f"reflect performance typical of the {sector} sector, suggesting these metrics "
                f"are consistent with broader industry characteristics."
            )
        
        # Explain company-specific signals
        if company_count > 0:
            company_metrics = [m.get('metric_name') for m in company_specific[:2]]  # Top 2
            company_list = ', '.join(company_metrics)
            summary_parts.append(
                f"Company-specific signals ({company_list}{'...' if company_count > 2 else ''}) "
                f"diverge from industry norms, indicating these are driven by unique company factors "
                f"such as operational choices, competitive positioning, or strategic decisions."
            )
        
        # Educational note
        summary_parts.append(
            "This classification helps distinguish what is typical for the industry versus "
            "what is unique to this company."
        )
        
        return ' '.join(summary_parts)
    
    def _create_empty_attribution(self, ticker: str, company_name: str) -> Dict[str, Any]:
        """Create empty attribution result when no data available."""
        return {
            'ticker': ticker,
            'company_name': company_name,
            'sector': 'Unknown',
            'industry_aligned_signals': [],
            'company_specific_signals': [],
            'attribution_summary': f'No metrics available for attribution analysis for {company_name}.'
        }
    
    def _mark_all_company_specific(
        self,
        ticker: str,
        company_name: str,
        metric_results: List[Dict]
    ) -> Dict[str, Any]:
        """
        Mark all metrics as company-specific when no industry data available.
        """
        company_specific = []
        for metric in metric_results:
            company_specific.append({
                **metric,
                'attribution_type': 'company-specific',
                'attribution_explanation': 'No industry context available - cannot compare to sector norms'
            })
        
        return {
            'ticker': ticker,
            'company_name': company_name,
            'sector': 'Unknown',
            'industry_aligned_signals': [],
            'company_specific_signals': company_specific,
            'attribution_summary': (
                f'No industry context available for {company_name}. '
                f'All {len(company_specific)} signals are classified as company-specific.'
            )
        }


# Convenience function for easy import
def classify_industry_company_attribution(
    fundamental_results: Dict[str, Any],
    industry_context: Dict[str, Any],
    snapshot: Any
) -> Dict[str, Any]:
    """
    Classify fundamental metrics as industry-aligned or company-specific.
    
    Args:
        fundamental_results: Output from FundamentalAnalyzer
        industry_context: Output from IndustryAnalyzer
        snapshot: DataSnapshot with company data
    
    Returns:
        Dict with classified signals and summary
    """
    attributor = IndustryCompanyAttributor()
    return attributor.classify_attribution(fundamental_results, industry_context, snapshot)
