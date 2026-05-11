"""
Backwards-compatible import wrapper for industry-vs-company attribution.
"""

from .analysis.industry_company_attributor import classify_industry_company_attribution, IndustryCompanyAttributor

__all__ = ['classify_industry_company_attribution', 'IndustryCompanyAttributor']
