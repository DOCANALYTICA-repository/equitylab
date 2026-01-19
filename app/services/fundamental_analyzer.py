"""
EquityLab Fundamental Analysis Engine

A service that performs explainable fundamental analysis on normalized stock data.
Thinks like a junior equity analyst - explains reasoning, not just numbers.

Dependencies:
    - pandas: Data manipulation library
"""

import logging
import pandas as pd
from typing import Dict, List, Optional, Any
from app.services.data_normalizer import DataSnapshot


# Configure logging
logger = logging.getLogger(__name__)


class FundamentalAnalyzer:
    """
    Service class for performing explainable fundamental analysis.
    
    Computes key fundamental metrics and provides human-readable explanations
    without generating buy/sell recommendations or price predictions.
    """
    
    def __init__(self):
        """Initialize the FundamentalAnalyzer service."""
        logger.info("FundamentalAnalyzer service initialized")
    
    def analyze(
        self, 
        snapshot: DataSnapshot, 
        metric_weights: Dict[str, float]
    ) -> Dict[str, Any]:
        """
        Perform fundamental analysis on a stock snapshot.
        
        Args:
            snapshot (DataSnapshot): Normalized stock data snapshot
            metric_weights (Dict[str, float]): User-defined weights (0-100) for metrics
                Expected keys: 'roe', 'revenue_growth', 'debt_equity'
        
        Returns:
            Dict[str, Any]: Analysis results containing:
                - metric_results: List of detailed metric analyses
                - summary: Overall fundamental quality assessment
        """
        logger.info(f"Starting fundamental analysis for {snapshot.ticker}")
        
        results = {
            'ticker': snapshot.ticker,
            'company_name': snapshot.metadata.get('company_name', 'N/A'),
            'metric_results': [],
            'summary': {}
        }
        
        # Analyze each requested metric
        if metric_weights.get('roe', 0) > 0:
            roe_result = self._analyze_roe(snapshot, metric_weights.get('roe', 0))
            if roe_result:
                results['metric_results'].append(roe_result)
        
        if metric_weights.get('revenue_growth', 0) > 0:
            revenue_result = self._analyze_revenue_growth(
                snapshot, 
                metric_weights.get('revenue_growth', 0)
            )
            if revenue_result:
                results['metric_results'].append(revenue_result)
        
        if metric_weights.get('debt_equity', 0) > 0:
            debt_result = self._analyze_debt_equity(
                snapshot, 
                metric_weights.get('debt_equity', 0)
            )
            if debt_result:
                results['metric_results'].append(debt_result)
        
        # Generate overall summary
        results['summary'] = self._generate_summary(results['metric_results'], snapshot)
        
        logger.info(f"Fundamental analysis completed for {snapshot.ticker}")
        return results
    
    def _analyze_roe(
        self, 
        snapshot: DataSnapshot, 
        weight: float
    ) -> Optional[Dict[str, Any]]:
        """
        Analyze Return on Equity (ROE).
        
        ROE = Net Income / Shareholders' Equity
        
        Args:
            snapshot (DataSnapshot): Stock data snapshot
            weight (float): User-assigned weight (0-100)
        
        Returns:
            Optional[Dict[str, Any]]: ROE analysis result or None
        """
        logger.info(f"Analyzing ROE for {snapshot.ticker}")
        
        try:
            # Check if financial data is available
            if snapshot.income_statement is None or snapshot.balance_sheet is None:
                logger.warning(f"Financial statements not available for ROE calculation")
                return self._create_unavailable_result(
                    'roe', 
                    weight, 
                    "Financial statements not available"
                )
            
            # Extract Net Income
            net_income = self._extract_metric(
                snapshot.income_statement, 
                ['Net Income', 'Net Income Common Stockholders']
            )
            
            # Extract Shareholders' Equity
            equity = self._extract_metric(
                snapshot.balance_sheet,
                ['Stockholders Equity', 'Total Stockholder Equity', 'Total Equity']
            )
            
            if net_income is None or equity is None:
                return self._create_unavailable_result(
                    'roe',
                    weight,
                    "Required metrics (Net Income or Equity) not found in financial statements"
                )
            
            # Get latest period values
            latest_income = net_income.iloc[-1]
            latest_equity = equity.iloc[-1]
            
            # Check for valid values
            if pd.isna(latest_income) or pd.isna(latest_equity) or latest_equity == 0:
                return self._create_unavailable_result(
                    'roe',
                    weight,
                    "Latest Net Income or Equity values are missing or zero"
                )
            
            # Calculate ROE
            roe_value = (latest_income / latest_equity) * 100
            
            # Determine trend if multiple periods available
            trend = 'stable'
            trend_explanation = ""
            
            if len(net_income) >= 2 and len(equity) >= 2:
                prev_income = net_income.iloc[-2]
                prev_equity = equity.iloc[-2]
                
                if not pd.isna(prev_income) and not pd.isna(prev_equity) and prev_equity != 0:
                    prev_roe = (prev_income / prev_equity) * 100
                    
                    if roe_value > prev_roe * 1.05:  # 5% improvement
                        trend = 'improving'
                        trend_explanation = f"ROE improved from {prev_roe:.2f}% to {roe_value:.2f}%"
                    elif roe_value < prev_roe * 0.95:  # 5% decline
                        trend = 'declining'
                        trend_explanation = f"ROE declined from {prev_roe:.2f}% to {roe_value:.2f}%"
                    else:
                        trend = 'stable'
                        trend_explanation = f"ROE remained relatively stable around {roe_value:.2f}%"
            
            # Determine confidence level
            periods_available = min(len(net_income), len(equity))
            if periods_available >= 4:
                confidence = 'high'
            elif periods_available >= 2:
                confidence = 'medium'
            else:
                confidence = 'low'
            
            # Generate explanation
            explanation = self._explain_roe(roe_value, trend, latest_income, latest_equity)
            
            result = {
                'metric_name': 'Return on Equity (ROE)',
                'computed_value': round(roe_value, 2),
                'unit': '%',
                'trend_direction': trend,
                'trend_explanation': trend_explanation,
                'weight_applied': weight,
                'confidence_level': confidence,
                'explanation': explanation,
                'data_used': {
                    'net_income': float(latest_income),
                    'shareholders_equity': float(latest_equity),
                    'periods_analyzed': periods_available
                }
            }
            
            logger.info(f"ROE calculated: {roe_value:.2f}% (trend: {trend}, confidence: {confidence})")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing ROE: {str(e)}")
            return self._create_unavailable_result('roe', weight, f"Error: {str(e)}")
    
    def _analyze_revenue_growth(
        self, 
        snapshot: DataSnapshot, 
        weight: float
    ) -> Optional[Dict[str, Any]]:
        """
        Analyze Revenue Growth over multiple periods.
        
        Args:
            snapshot (DataSnapshot): Stock data snapshot
            weight (float): User-assigned weight (0-100)
        
        Returns:
            Optional[Dict[str, Any]]: Revenue growth analysis result or None
        """
        logger.info(f"Analyzing Revenue Growth for {snapshot.ticker}")
        
        try:
            if snapshot.income_statement is None:
                return self._create_unavailable_result(
                    'revenue_growth',
                    weight,
                    "Income statement not available"
                )
            
            # Extract revenue
            revenue = self._extract_metric(
                snapshot.income_statement,
                ['Total Revenue', 'Revenue']
            )
            
            if revenue is None or len(revenue) < 2:
                return self._create_unavailable_result(
                    'revenue_growth',
                    weight,
                    "Insufficient revenue data (need at least 2 periods)"
                )
            
            # Calculate period-over-period growth rates
            growth_rates = []
            for i in range(1, len(revenue)):
                current = revenue.iloc[i]
                previous = revenue.iloc[i-1]
                
                if not pd.isna(current) and not pd.isna(previous) and previous != 0:
                    growth_rate = ((current - previous) / previous) * 100
                    growth_rates.append(growth_rate)
            
            if not growth_rates:
                return self._create_unavailable_result(
                    'revenue_growth',
                    weight,
                    "Could not calculate growth rates (missing or zero values)"
                )
            
            # Calculate average growth rate
            avg_growth = sum(growth_rates) / len(growth_rates)
            latest_growth = growth_rates[-1]
            
            # Determine trend
            if len(growth_rates) >= 2:
                if latest_growth > avg_growth:
                    trend = 'improving'
                    trend_explanation = f"Latest growth ({latest_growth:.2f}%) exceeds average ({avg_growth:.2f}%)"
                elif latest_growth < avg_growth * 0.8:
                    trend = 'declining'
                    trend_explanation = f"Latest growth ({latest_growth:.2f}%) below average ({avg_growth:.2f}%)"
                else:
                    trend = 'stable'
                    trend_explanation = f"Growth rate stable around {avg_growth:.2f}%"
            else:
                trend = 'stable'
                trend_explanation = f"Single period growth: {latest_growth:.2f}%"
            
            # Determine confidence
            if len(growth_rates) >= 3:
                confidence = 'high'
            elif len(growth_rates) >= 2:
                confidence = 'medium'
            else:
                confidence = 'low'
            
            # Generate explanation
            explanation = self._explain_revenue_growth(
                avg_growth, 
                latest_growth, 
                revenue.iloc[-1], 
                revenue.iloc[-2]
            )
            
            result = {
                'metric_name': 'Revenue Growth',
                'computed_value': round(avg_growth, 2),
                'latest_period_growth': round(latest_growth, 2),
                'unit': '%',
                'trend_direction': trend,
                'trend_explanation': trend_explanation,
                'weight_applied': weight,
                'confidence_level': confidence,
                'explanation': explanation,
                'data_used': {
                    'latest_revenue': float(revenue.iloc[-1]),
                    'previous_revenue': float(revenue.iloc[-2]),
                    'periods_analyzed': len(growth_rates) + 1
                }
            }
            
            logger.info(f"Revenue Growth calculated: {avg_growth:.2f}% avg (trend: {trend})")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing revenue growth: {str(e)}")
            return self._create_unavailable_result('revenue_growth', weight, f"Error: {str(e)}")
    
    def _analyze_debt_equity(
        self, 
        snapshot: DataSnapshot, 
        weight: float
    ) -> Optional[Dict[str, Any]]:
        """
        Analyze Debt-to-Equity ratio.
        
        D/E Ratio = Total Debt / Shareholders' Equity
        
        Args:
            snapshot (DataSnapshot): Stock data snapshot
            weight (float): User-assigned weight (0-100)
        
        Returns:
            Optional[Dict[str, Any]]: Debt-to-equity analysis result or None
        """
        logger.info(f"Analyzing Debt-to-Equity for {snapshot.ticker}")
        
        try:
            if snapshot.balance_sheet is None:
                return self._create_unavailable_result(
                    'debt_equity',
                    weight,
                    "Balance sheet not available"
                )
            
            # Extract Total Debt
            debt = self._extract_metric(
                snapshot.balance_sheet,
                ['Total Debt', 'Long Term Debt', 'Net Debt']
            )
            
            # Extract Shareholders' Equity
            equity = self._extract_metric(
                snapshot.balance_sheet,
                ['Stockholders Equity', 'Total Stockholder Equity', 'Total Equity']
            )
            
            if debt is None or equity is None:
                return self._create_unavailable_result(
                    'debt_equity',
                    weight,
                    "Required metrics (Debt or Equity) not found"
                )
            
            # Get latest values
            latest_debt = debt.iloc[-1]
            latest_equity = equity.iloc[-1]
            
            if pd.isna(latest_debt) or pd.isna(latest_equity) or latest_equity == 0:
                return self._create_unavailable_result(
                    'debt_equity',
                    weight,
                    "Latest Debt or Equity values are missing or zero"
                )
            
            # Calculate D/E ratio
            de_ratio = latest_debt / latest_equity
            
            # Determine trend
            trend = 'stable'
            trend_explanation = ""
            
            if len(debt) >= 2 and len(equity) >= 2:
                prev_debt = debt.iloc[-2]
                prev_equity = equity.iloc[-2]
                
                if not pd.isna(prev_debt) and not pd.isna(prev_equity) and prev_equity != 0:
                    prev_de = prev_debt / prev_equity
                    
                    if de_ratio > prev_de * 1.1:  # 10% increase
                        trend = 'declining'  # Higher D/E is worse
                        trend_explanation = f"D/E ratio increased from {prev_de:.2f} to {de_ratio:.2f} (higher leverage)"
                    elif de_ratio < prev_de * 0.9:  # 10% decrease
                        trend = 'improving'  # Lower D/E is better
                        trend_explanation = f"D/E ratio decreased from {prev_de:.2f} to {de_ratio:.2f} (lower leverage)"
                    else:
                        trend = 'stable'
                        trend_explanation = f"D/E ratio stable around {de_ratio:.2f}"
            
            # Determine confidence
            periods_available = min(len(debt), len(equity))
            if periods_available >= 4:
                confidence = 'high'
            elif periods_available >= 2:
                confidence = 'medium'
            else:
                confidence = 'low'
            
            # Generate explanation
            explanation = self._explain_debt_equity(de_ratio, trend, latest_debt, latest_equity)
            
            result = {
                'metric_name': 'Debt-to-Equity Ratio',
                'computed_value': round(de_ratio, 2),
                'unit': 'ratio',
                'trend_direction': trend,
                'trend_explanation': trend_explanation,
                'weight_applied': weight,
                'confidence_level': confidence,
                'explanation': explanation,
                'data_used': {
                    'total_debt': float(latest_debt),
                    'shareholders_equity': float(latest_equity),
                    'periods_analyzed': periods_available
                }
            }
            
            logger.info(f"D/E Ratio calculated: {de_ratio:.2f} (trend: {trend})")
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing debt-to-equity: {str(e)}")
            return self._create_unavailable_result('debt_equity', weight, f"Error: {str(e)}")
    
    def _extract_metric(
        self, 
        dataframe: pd.DataFrame, 
        possible_names: List[str]
    ) -> Optional[pd.Series]:
        """
        Extract a metric from financial statement by trying multiple possible names.
        
        Args:
            dataframe (pd.DataFrame): Financial statement dataframe
            possible_names (List[str]): List of possible metric names to try
        
        Returns:
            Optional[pd.Series]: Metric data series or None
        """
        for name in possible_names:
            if name in dataframe.index:
                logger.debug(f"Found metric: {name}")
                return dataframe.loc[name]
        
        logger.warning(f"Metric not found. Tried: {possible_names}")
        return None
    
    def _create_unavailable_result(
        self, 
        metric_key: str, 
        weight: float, 
        reason: str
    ) -> Dict[str, Any]:
        """
        Create a result object for unavailable metrics.
        
        Args:
            metric_key (str): Metric identifier
            weight (float): User-assigned weight
            reason (str): Reason why metric is unavailable
        
        Returns:
            Dict[str, Any]: Unavailable result structure
        """
        metric_names = {
            'roe': 'Return on Equity (ROE)',
            'revenue_growth': 'Revenue Growth',
            'debt_equity': 'Debt-to-Equity Ratio'
        }
        
        return {
            'metric_name': metric_names.get(metric_key, metric_key),
            'computed_value': None,
            'unit': 'N/A',
            'trend_direction': 'unavailable',
            'trend_explanation': reason,
            'weight_applied': weight,
            'confidence_level': 'low',
            'explanation': f"This metric could not be calculated. Reason: {reason}",
            'data_used': {}
        }
    
    def _explain_roe(
        self, 
        roe: float, 
        trend: str, 
        net_income: float, 
        equity: float
    ) -> str:
        """Generate human-readable explanation for ROE."""
        
        # Assess ROE quality
        if roe > 20:
            quality = "excellent"
            context = "The company generates strong returns on shareholder investments."
        elif roe > 15:
            quality = "good"
            context = "The company shows solid profitability relative to equity."
        elif roe > 10:
            quality = "moderate"
            context = "The company generates acceptable returns on equity."
        elif roe > 0:
            quality = "weak"
            context = "The company's returns on equity are below industry standards."
        else:
            quality = "negative"
            context = "The company is currently unprofitable."
        
        explanation = f"ROE of {roe:.2f}% is considered {quality}. {context} "
        explanation += f"This was calculated using Net Income of {self._format_number(net_income)} "
        explanation += f"divided by Shareholders' Equity of {self._format_number(equity)}. "
        
        if trend == 'improving':
            explanation += "The positive trend suggests improving efficiency in using shareholder capital."
        elif trend == 'declining':
            explanation += "The declining trend warrants attention as it suggests decreasing profitability."
        
        return explanation
    
    def _explain_revenue_growth(
        self, 
        avg_growth: float, 
        latest_growth: float, 
        latest_revenue: float, 
        prev_revenue: float
    ) -> str:
        """Generate human-readable explanation for revenue growth."""
        
        # Assess growth quality
        if avg_growth > 15:
            quality = "strong"
            context = "The company is experiencing robust top-line expansion."
        elif avg_growth > 8:
            quality = "healthy"
            context = "The company shows steady revenue growth."
        elif avg_growth > 3:
            quality = "moderate"
            context = "The company exhibits modest revenue growth."
        elif avg_growth > 0:
            quality = "slow"
            context = "Revenue is growing but at a slower pace."
        else:
            quality = "negative"
            context = "The company is experiencing revenue contraction."
        
        explanation = f"Average revenue growth of {avg_growth:.2f}% is {quality}. {context} "
        explanation += f"Latest period revenue of {self._format_number(latest_revenue)} "
        explanation += f"compared to previous period {self._format_number(prev_revenue)} "
        explanation += f"represents a growth of {latest_growth:.2f}%. "
        
        return explanation
    
    def _explain_debt_equity(
        self, 
        de_ratio: float, 
        trend: str, 
        debt: float, 
        equity: float
    ) -> str:
        """Generate human-readable explanation for debt-to-equity ratio."""
        
        # Assess leverage quality
        if de_ratio < 0.3:
            quality = "conservative"
            context = "The company has very low financial leverage, indicating strong financial stability."
        elif de_ratio < 0.7:
            quality = "moderate"
            context = "The company maintains a balanced capital structure."
        elif de_ratio < 1.5:
            quality = "elevated"
            context = "The company has notable leverage, which increases financial risk."
        else:
            quality = "high"
            context = "The company is highly leveraged, which may pose financial risk."
        
        explanation = f"Debt-to-Equity ratio of {de_ratio:.2f} is {quality}. {context} "
        explanation += f"This was calculated using Total Debt of {self._format_number(debt)} "
        explanation += f"divided by Shareholders' Equity of {self._format_number(equity)}. "
        
        if trend == 'improving':
            explanation += "The decreasing ratio suggests the company is reducing leverage."
        elif trend == 'declining':
            explanation += "The increasing ratio indicates rising leverage, which should be monitored."
        
        return explanation
    
    def _format_number(self, value: float) -> str:
        """Format large numbers for readability."""
        if abs(value) >= 1e12:
            return f"₹{value/1e12:.2f}T"
        elif abs(value) >= 1e9:
            return f"₹{value/1e9:.2f}B"
        elif abs(value) >= 1e6:
            return f"₹{value/1e6:.2f}M"
        else:
            return f"₹{value:,.0f}"
    
    def _generate_summary(
        self, 
        metric_results: List[Dict[str, Any]], 
        snapshot: DataSnapshot
    ) -> Dict[str, Any]:
        """
        Generate an overall summary of fundamental quality.
        
        Args:
            metric_results (List[Dict]): List of individual metric results
            snapshot (DataSnapshot): Stock data snapshot
        
        Returns:
            Dict[str, Any]: Summary containing quality assessment and key points
        """
        logger.info("Generating fundamental analysis summary")
        
        # Count available vs unavailable metrics
        available_metrics = [m for m in metric_results if m['computed_value'] is not None]
        unavailable_metrics = [m for m in metric_results if m['computed_value'] is None]
        
        # Identify strengths and risks
        strengths = []
        risks = []
        
        for metric in available_metrics:
            if metric['trend_direction'] == 'improving':
                strengths.append(f"{metric['metric_name']} showing positive trend")
            elif metric['trend_direction'] == 'declining':
                risks.append(f"{metric['metric_name']} showing negative trend")
            
            # Specific metric assessments
            if 'ROE' in metric['metric_name']:
                if metric['computed_value'] and metric['computed_value'] > 15:
                    strengths.append("Strong return on equity indicating efficient capital use")
                elif metric['computed_value'] and metric['computed_value'] < 10:
                    risks.append("Below-average return on equity")
            
            if 'Revenue Growth' in metric['metric_name']:
                if metric['computed_value'] and metric['computed_value'] > 10:
                    strengths.append("Robust revenue growth trajectory")
                elif metric['computed_value'] and metric['computed_value'] < 3:
                    risks.append("Slow revenue growth may indicate market challenges")
            
            if 'Debt-to-Equity' in metric['metric_name']:
                if metric['computed_value'] and metric['computed_value'] < 0.5:
                    strengths.append("Conservative leverage provides financial flexibility")
                elif metric['computed_value'] and metric['computed_value'] > 1.5:
                    risks.append("High leverage increases financial risk")
        
        # Generate overall quality assessment
        if not available_metrics:
            overall_quality = "Insufficient data available for fundamental assessment"
        else:
            improving_count = sum(1 for m in available_metrics if m['trend_direction'] == 'improving')
            declining_count = sum(1 for m in available_metrics if m['trend_direction'] == 'declining')
            
            if improving_count > declining_count:
                overall_quality = f"{snapshot.metadata.get('company_name', snapshot.ticker)} demonstrates improving fundamental characteristics based on available metrics."
            elif declining_count > improving_count:
                overall_quality = f"{snapshot.metadata.get('company_name', snapshot.ticker)} shows some fundamental challenges based on recent trends."
            else:
                overall_quality = f"{snapshot.metadata.get('company_name', snapshot.ticker)} exhibits stable fundamental characteristics."
        
        # Add data availability note if needed
        if unavailable_metrics:
            data_note = f"Note: {len(unavailable_metrics)} metric(s) could not be calculated due to missing data."
        else:
            data_note = "All requested metrics were successfully calculated."
        
        summary = {
            'overall_fundamental_quality': overall_quality,
            'key_strengths': strengths if strengths else ["Analysis limited by available data"],
            'key_risks': risks if risks else ["No significant risks identified from available metrics"],
            'data_availability': {
                'metrics_analyzed': len(available_metrics),
                'metrics_unavailable': len(unavailable_metrics),
                'note': data_note
            }
        }
        
        return summary


# Convenience function
def analyze_fundamentals(
    snapshot: DataSnapshot, 
    metric_weights: Dict[str, float]
) -> Dict[str, Any]:
    """
    Convenience function to perform fundamental analysis.
    
    Args:
        snapshot (DataSnapshot): Normalized stock data snapshot
        metric_weights (Dict[str, float]): Metric weights (0-100)
    
    Returns:
        Dict[str, Any]: Analysis results
    """
    analyzer = FundamentalAnalyzer()
    return analyzer.analyze(snapshot, metric_weights)


if __name__ == "__main__":
    # Example usage
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("FundamentalAnalyzer Service - Test Mode")
    print("=" * 60)
    print("\nThis service requires a DataSnapshot from the normalizer.")
    print("Example integration:")
    print("""
    from app.services.data_fetcher import fetch_stock_data
    from app.services.data_normalizer import normalize_stock_data
    from app.services.fundamental_analyzer import analyze_fundamentals
    
    # Fetch and normalize data
    raw_data = fetch_stock_data("RELIANCE.NS")
    snapshot = normalize_stock_data(raw_data)
    
    # Define metric weights (user preferences)
    weights = {
        'roe': 80,
        'revenue_growth': 70,
        'debt_equity': 60
    }
    
    # Analyze fundamentals
    results = analyze_fundamentals(snapshot, weights)
    
    # Display results
    for metric in results['metric_results']:
        print(f"{metric['metric_name']}: {metric['computed_value']}")
        print(f"Explanation: {metric['explanation']}")
    
    print(results['summary']['overall_fundamental_quality'])
    """)
