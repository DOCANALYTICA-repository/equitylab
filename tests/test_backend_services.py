"""
EquityLab - Backend Service Unit Tests

Comprehensive unit tests for all backend analysis services.
Required by testing2.txt Phase 2.
"""

import pytest
import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.services.data_normalizer import DataSnapshot
from app.services.fundamental_analyzer import FundamentalAnalyzer
from app.services.technical_analyzer import TechnicalAnalyzer
from app.services.signal_aligner import SignalAligner
from app.services.industry_analyzer import IndustryAnalyzer
from app.services.industry_company_attributor import IndustryCompanyAttributor
from app.services.current_affairs_context import CurrentAffairsContextEngine
from app.services.insight_attributor import InsightAttributor


# ==================== FIXTURES ====================

@pytest.fixture
def metric_weights():
    """Standard metric weights for testing"""
    return {
        'roe': 70,
        'revenue_growth': 80,
        'debt_equity': 60
    }


@pytest.fixture
def complete_snapshot():
    """Complete DataSnapshot with all financial data"""
    balance_sheet = pd.DataFrame({
        'Total Equity': [500000, 450000, 400000],
        'Total Debt': [125000, 100000, 90000],
        'Current Assets': [750000, 700000, 650000],
        'Current Liabilities': [500000, 450000, 420000]
    }, index=pd.to_datetime(['2023-12-31', '2022-12-31', '2021-12-31']))
    
    income_statement = pd.DataFrame({
        'Total Revenue': [1000000, 900000, 800000],
        'Net Income': [75000, 67500, 60000],
        'Operating Income': [90000, 81000, 72000]
    }, index=pd.to_datetime(['2023-12-31', '2022-12-31', '2021-12-31']))
    
    dates = pd.date_range(end=datetime.now(), periods=100, freq='D')
    prices = 100 + np.cumsum(np.random.randn(100) * 2)
    price_data = pd.DataFrame({
        'Close': prices,
        'Volume': np.random.randint(1000000, 5000000, 100)
    }, index=dates)
    
    return DataSnapshot(
        ticker='RELIANCE.NS',
        fetch_timestamp=datetime.now(),
        price_data=price_data,
        income_statement=income_statement,
        balance_sheet=balance_sheet,
        cash_flow=None,
        metadata={'currency': 'INR', 'exchange': 'NSE', 'company_name': 'Reliance Industries'}
    )


@pytest.fixture
def partial_snapshot():
    """Partial DataSnapshot (minimal data)"""
    balance_sheet = pd.DataFrame({
        'Total Equity': [100000]
    }, index=pd.to_datetime(['2023-12-31']))
    
    price_data = pd.DataFrame({
        'Close': [50, 52, 51],
        'Volume': [500000] * 3
    }, index=pd.date_range(end=datetime.now(), periods=3, freq='D'))
    
    return DataSnapshot(
        ticker='PARTIAL.NS',
        fetch_timestamp=datetime.now(),
        price_data=price_data,
        income_statement=None,
        balance_sheet=balance_sheet,
        cash_flow=None,
        metadata={'currency': 'INR'}
    )


# ==================== FUNDAMENTAL ANALYZER TESTS ====================

class TestFundamentalAnalyzer:
    """Test Fundamental Analysis Service"""
    
    def test_analyzer_initializes(self):
        """Analyzer should initialize without errors"""
        analyzer = FundamentalAnalyzer()
        assert analyzer is not None
    
    def test_analyze_with_complete_data(self, complete_snapshot, metric_weights):
        """Analysis with complete data should return results"""
        analyzer = FundamentalAnalyzer()
        result = analyzer.analyze(complete_snapshot, metric_weights)
        
        assert result is not None
        assert isinstance(result, dict)
    
    def test_analyze_handles_partial_data(self, partial_snapshot, metric_weights):
        """Analysis should handle partial data gracefully"""
        analyzer = FundamentalAnalyzer()
        result = analyzer.analyze(partial_snapshot, metric_weights)
        
        assert result is not None
        # Should not crash even with missing data
    
    def test_no_prohibited_language_in_output(self, complete_snapshot, metric_weights):
        """Output must not contain prohibited financial advice language"""
        analyzer = FundamentalAnalyzer()
        result = analyzer.analyze(complete_snapshot, metric_weights)
        
        result_str = str(result).lower()
        prohibited = ['buy', 'sell', 'hold', 'recommend', 'target', 'outperform']
        
        for word in prohibited:
            assert word not in result_str, f"Found prohibited word: {word}"


# ==================== TECHNICAL ANALYZER TESTS ====================

class TestTechnicalAnalyzer:
    """Test Technical Analysis Service"""
    
    def test_analyzer_initializes(self):
        """Analyzer should initialize without errors"""
        analyzer = TechnicalAnalyzer()
        assert analyzer is not None
    
    def test_analyze_with_sufficient_data(self, complete_snapshot):
        """Analysis with sufficient price data should work"""
        analyzer = TechnicalAnalyzer()
        result = analyzer.analyze(complete_snapshot)
        
        assert result is not None
        assert isinstance(result, dict)
    
    def test_handles_insufficient_data(self, partial_snapshot):
        """Should handle insufficient price data gracefully"""
        analyzer = TechnicalAnalyzer()
        result = analyzer.analyze(partial_snapshot)
        
        assert result is not None
        # Should return something even with minimal data
    
    def test_no_prohibited_language_in_output(self, complete_snapshot):
        """Output must not contain prohibited language"""
        analyzer = TechnicalAnalyzer()
        result = analyzer.analyze(complete_snapshot)
        
        result_str = str(result).lower()
        prohibited = ['buy', 'sell', 'hold', 'recommend', 'target']
        
        for word in prohibited:
            assert word not in result_str, f"Found prohibited word: {word}"


# ==================== SIGNAL ALIGNER TESTS ====================

class TestSignalAligner:
    """Test Signal Alignment Service"""
    
    def test_aligner_initializes(self):
        """Aligner should initialize without errors"""
        aligner = SignalAligner()
        assert aligner is not None
    
    def test_align_with_data(self, complete_snapshot, metric_weights):
        """Signal alignment should work with valid data"""
        fund_analyzer = FundamentalAnalyzer()
        tech_analyzer = TechnicalAnalyzer()
        aligner = SignalAligner()
        attributor = InsightAttributor()
        
        fund_result = fund_analyzer.analyze(complete_snapshot, metric_weights)
        tech_result = tech_analyzer.analyze(complete_snapshot, metric_weights)
        fund_attr = attributor.attribute_insights(fund_result)
        tech_attr = attributor.attribute_technical_insights(tech_result, metric_weights)
        
        aligned = aligner.align_signals(fund_result, fund_attr, tech_result, tech_attr)
        
        assert aligned is not None
        assert isinstance(aligned, dict)
    
    def test_no_advice_in_alignment(self, complete_snapshot, metric_weights):
        """Alignment output must not give advice"""
        fund_analyzer = FundamentalAnalyzer()
        tech_analyzer = TechnicalAnalyzer()
        aligner = SignalAligner()
        attributor = InsightAttributor()
        
        fund_result = fund_analyzer.analyze(complete_snapshot, metric_weights)
        tech_result = tech_analyzer.analyze(complete_snapshot, metric_weights)
        fund_attr = attributor.attribute_insights(fund_result)
        tech_attr = attributor.attribute_technical_insights(tech_result, metric_weights)
        aligned = aligner.align_signals(fund_result, fund_attr, tech_result, tech_attr)
        
        aligned_str = str(aligned).lower()
        prohibited = ['buy', 'sell', 'hold', 'recommend', 'should', 'must']
        
        for word in prohibited:
            assert word not in aligned_str, f"Found prohibited word: {word}"


# ==================== INDUSTRY ANALYZER TESTS ====================

class TestIndustryAnalyzer:
    """Test Industry Analysis Service"""
    
    def test_analyzer_initializes(self):
        """Analyzer should initialize without errors"""
        analyzer = IndustryAnalyzer()
        assert analyzer is not None
    
    def test_analyze_known_ticker(self, complete_snapshot):
        """Should analyze known tickers"""
        analyzer = IndustryAnalyzer()
        result = analyzer.analyze(complete_snapshot.ticker, complete_snapshot)
        
        assert result is not None
        assert isinstance(result, dict)
    
    def test_analyze_unknown_ticker(self):
        """Should handle unknown tickers gracefully"""
        analyzer = IndustryAnalyzer()
        
        # Create minimal snapshot for unknown ticker
        snapshot = DataSnapshot(
            ticker='UNKNOWN.NS',
            fetch_timestamp=datetime.now(),
            price_data=None,
            income_statement=None,
            balance_sheet=None,
            cash_flow=None,
            metadata={}
        )
        
        result = analyzer.analyze('UNKNOWN.NS', snapshot)
        
        assert result is not None
        # Should provide inference prompts or default industry
    
    def test_no_evaluative_language(self, complete_snapshot):
        """Should not rank or evaluate industries"""
        analyzer = IndustryAnalyzer()
        result = analyzer.analyze(complete_snapshot.ticker, complete_snapshot)
        
        result_str = str(result).lower()
        prohibited = ['best', 'worst', 'top', 'bottom', 'superior', 'inferior']
        
        for word in prohibited:
            assert word not in result_str, f"Found evaluative word: {word}"


# ==================== INDUSTRY-COMPANY ATTRIBUTOR TESTS ====================

class TestIndustryCompanyAttributor:
    """Test Industry vs Company Attribution Service"""
    
    def test_attributor_initializes(self):
        """Attributor should initialize without errors"""
        attributor = IndustryCompanyAttributor()
        assert attributor is not None
    
    def test_classify_attribution(self, complete_snapshot, metric_weights):
        """Should classify metrics as industry or company-specific"""
        attributor = IndustryCompanyAttributor()
        fund_analyzer = FundamentalAnalyzer()
        industry_analyzer = IndustryAnalyzer()
        
        fund_result = fund_analyzer.analyze(complete_snapshot, metric_weights)
        industry_context = industry_analyzer.analyze(complete_snapshot.ticker, complete_snapshot)
        attribution = attributor.classify_attribution(fund_result, industry_context, complete_snapshot)
        
        assert attribution is not None
        assert isinstance(attribution, dict)
    
    def test_no_ranking_language(self, complete_snapshot, metric_weights):
        """Should not rank company vs industry as better/worse"""
        attributor = IndustryCompanyAttributor()
        fund_analyzer = FundamentalAnalyzer()
        industry_analyzer = IndustryAnalyzer()
        
        fund_result = fund_analyzer.analyze(complete_snapshot, metric_weights)
        industry_context = industry_analyzer.analyze(complete_snapshot.ticker, complete_snapshot)
        attribution = attributor.classify_attribution(fund_result, industry_context, complete_snapshot)
        
        attr_str = str(attribution).lower()
        prohibited = ['better', 'worse', 'superior', 'inferior', 'best', 'worst']
        
        for word in prohibited:
            assert word not in attr_str, f"Found ranking word: {word}"


# ==================== CURRENT AFFAIRS TESTS ====================

class TestCurrentAffairsContext:
    """Test Current Affairs Context Engine"""
    
    def test_engine_initializes(self):
        """Engine should initialize without errors"""
        engine = CurrentAffairsContextEngine()
        assert engine is not None
    
    def test_get_context_for_ticker(self):
        """Should return context for tickers"""
        engine = CurrentAffairsContextEngine()
        result = engine.get_current_context('RELIANCE.NS')
        
        assert result is not None
        assert isinstance(result, dict)
    
    def test_handles_unknown_ticker(self):
        """Should handle unknown tickers gracefully"""
        engine = CurrentAffairsContextEngine()
        result = engine.get_current_context('UNKNOWN.NS')
        
        assert result is not None
        # Should return empty or default context
    
    def test_no_predictive_language(self):
        """Should not make predictions about future"""
        engine = CurrentAffairsContextEngine()
        result = engine.get_current_context('RELIANCE.NS')
        
        result_str = str(result).lower()
        # Check for predictive phrases (not just mentions of forecasts in news)
        prohibited = ['will rise', 'will fall', 'going to', 'we predict', 'predicting specific']
        
        for phrase in prohibited:
            assert phrase not in result_str, f"Found predictive phrase: {phrase}"


# ==================== INSIGHT ATTRIBUTOR TESTS ====================

class TestInsightAttributor:
    """Test Insight Attribution Service"""
    
    def test_attributor_initializes(self):
        """Attributor should initialize without errors"""
        attributor = InsightAttributor()
        assert attributor is not None
    
    def test_attribute_insights(self, complete_snapshot, metric_weights):
        """Should attribute insights to data sources"""
        attributor = InsightAttributor()
        fund_analyzer = FundamentalAnalyzer()
        
        fund_result = fund_analyzer.analyze(complete_snapshot, metric_weights)
        insights = attributor.attribute_insights(fund_result)
        
        assert insights is not None
        assert isinstance(insights, dict)
    
    def test_handles_empty_metrics(self):
        """Should handle empty metric results"""
        attributor = InsightAttributor()
        
        empty_result = {'metrics': [], 'ticker': 'TEST.NS'}
        insights = attributor.attribute_insights(empty_result)
        
        assert insights is not None


# ==================== INTEGRATION TESTS ====================

class TestServiceIntegration:
    """Test integration between services"""
    
    def test_full_analysis_pipeline(self, complete_snapshot, metric_weights):
        """Full pipeline should complete without errors"""
        fund = FundamentalAnalyzer()
        tech = TechnicalAnalyzer()
        aligner = SignalAligner()
        attributor = InsightAttributor()
        
        fund_result = fund.analyze(complete_snapshot, metric_weights)
        tech_result = tech.analyze(complete_snapshot, metric_weights)
        fund_attr = attributor.attribute_insights(fund_result)
        tech_attr = attributor.attribute_technical_insights(tech_result, metric_weights)
        aligned = aligner.align_signals(fund_result, fund_attr, tech_result, tech_attr)
        
        assert fund_result is not None
        assert tech_result is not None
        assert aligned is not None
    
    def test_pipeline_no_prohibited_language(self, complete_snapshot, metric_weights):
        """Entire pipeline must be free of prohibited language"""
        fund = FundamentalAnalyzer()
        tech = TechnicalAnalyzer()
        aligner = SignalAligner()
        industry = IndustryAnalyzer()
        attributor = InsightAttributor()
        
        fund_result = fund.analyze(complete_snapshot, metric_weights)
        tech_result = tech.analyze(complete_snapshot, metric_weights)
        fund_attr = attributor.attribute_insights(fund_result)
        tech_attr = attributor.attribute_technical_insights(tech_result, metric_weights)
        aligned = aligner.align_signals(fund_result, fund_attr, tech_result, tech_attr)
        ind_result = industry.analyze(complete_snapshot.ticker, complete_snapshot)
        
        combined = str(fund_result) + str(tech_result) + str(aligned) + str(ind_result)
        combined_lower = combined.lower()
        
        prohibited = ['buy', 'sell', 'hold', 'recommend', 'target', 'outperform', 
                     'will rise', 'will fall', 'you should', 'we recommend']
        
        for phrase in prohibited:
            assert phrase not in combined_lower, f"Pipeline contains prohibited: {phrase}"


if __name__ == '__main__':
    pytest.main([__file__, '-v', '--tb=short'])
