"""
EquityLab Technical Analysis Engine

A service responsible for explainable, trend-focused technical analysis
using price data from a DataSnapshot. Computes moving averages, RSI,
and trend assessments with educational explanations.

Dependencies:
    - pandas: Data manipulation
    - numpy: Numerical calculations
"""

import logging
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, List, Tuple
from datetime import datetime


# Configure logging
logger = logging.getLogger(__name__)


class TechnicalAnalyzer:
    """
    Technical analysis service for computing indicators and trend assessments.
    
    Computes:
    - Moving Averages (50-day and 200-day SMA)
    - RSI (14-period Relative Strength Index)
    - Trend Assessment (uptrend/downtrend/sideways)
    
    Design Philosophy:
    - Explain what the chart is saying, not what to do
    - No buy/sell signals or price predictions
    - Deterministic, analyst-style reasoning
    - Educational transparency
    """
    
    def __init__(self):
        """Initialize the TechnicalAnalyzer service."""
        logger.info("TechnicalAnalyzer service initialized")
    
    def analyze(self, snapshot, metric_weights: Optional[Dict[str, float]] = None) -> Dict[str, Any]:
        """
        Perform comprehensive technical analysis on a DataSnapshot.
        
        Args:
            snapshot: DataSnapshot instance with price data
            metric_weights: Optional dict with weights for 'moving_avg' and 'rsi'
                          (not used for calculations, passed through for metadata)
        
        Returns:
            Dict[str, Any]: Technical analysis results containing:
                - metric_results: List of indicator results
                - summary: Overall technical state and key observations
        """
        logger.info(f"Starting technical analysis for {snapshot.ticker}")
        logger.info(f"[FORENSIC] === TECHNICAL ANALYSIS ENTRY ===")
        
        # Initialize results
        metric_results = []
        
        # Validate price data
        if snapshot.price_data is None or snapshot.price_data.empty:
            logger.warning(f"No price data available for {snapshot.ticker}")
            logger.info(f"[FORENSIC] ABORT: No price data")
            return self._empty_results(snapshot.ticker, "No price data available")
        
        price_data = snapshot.price_data.copy()
        
        # Debug logging: Show what we have
        logger.info(f"[DEBUG] Available columns: {list(price_data.columns)}")
        logger.info(f"[DEBUG] Number of rows: {len(price_data)}")
        if len(price_data) > 0:
            logger.info(f"[DEBUG] Date range: {price_data.index[0]} to {price_data.index[-1]}")
        
        # FORENSIC: Detailed data diagnostics
        if 'close' in price_data.columns:
            close_col = price_data['close']
            logger.info(f"[FORENSIC] Close column stats:")
            logger.info(f"[FORENSIC]   Shape: {close_col.shape}")
            logger.info(f"[FORENSIC]   Min: {close_col.min():.2f}")
            logger.info(f"[FORENSIC]   Max: {close_col.max():.2f}")
            logger.info(f"[FORENSIC]   NaN count: {close_col.isna().sum()}")
            logger.info(f"[FORENSIC]   First value: {close_col.iloc[0]:.2f}")
            logger.info(f"[FORENSIC]   Last value: {close_col.iloc[-1]:.2f}")
        
        # Ensure we have required columns (only 'close' is mandatory)
        if 'close' not in price_data.columns:
            logger.warning(f"Missing required 'close' column for {snapshot.ticker}")
            logger.info(f"[FORENSIC] ABORT: Missing close column")
            return self._empty_results(snapshot.ticker, "Missing required 'close' column")
        
        # Get current price
        try:
            current_price = float(price_data['close'].iloc[-1])
        except (IndexError, ValueError) as e:
            logger.error(f"Cannot extract current price: {e}")
            return self._empty_results(snapshot.ticker, "Cannot determine current price")
        
        # 1. Moving Averages Analysis
        ma_result = self._analyze_moving_averages(price_data, current_price)
        if ma_result:
            metric_results.append(ma_result)
        
        # 2. RSI Analysis
        rsi_result = self._analyze_rsi(price_data, current_price)
        if rsi_result:
            metric_results.append(rsi_result)
        
        # 3. Trend Assessment
        trend_result = self._analyze_trend(price_data, current_price, ma_result, rsi_result)
        if trend_result:
            metric_results.append(trend_result)
        
        # Generate summary
        summary = self._generate_summary(snapshot.ticker, metric_results, current_price)
        
        logger.info(f"Technical analysis completed for {snapshot.ticker} with {len(metric_results)} indicators")
        
        # FORENSIC: Log what we're returning
        logger.info(f"[FORENSIC] === TECHNICAL ANALYSIS EXIT ===")
        logger.info(f"[FORENSIC] Indicators returned: {len(metric_results)}")
        for idx, metric in enumerate(metric_results):
            logger.info(f"[FORENSIC]   [{idx+1}] {metric.get('indicator_name')}: regime={metric.get('regime')}, confidence={metric.get('confidence_level')}")
        
        return {
            'ticker': snapshot.ticker,
            'company_name': snapshot.metadata.get('company_name', snapshot.ticker),
            'metric_results': metric_results,
            'summary': summary
        }
    
    def _analyze_moving_averages(self, price_data: pd.DataFrame, current_price: float) -> Optional[Dict[str, Any]]:
        """
        Analyze moving averages (50-day and 200-day SMA).
        
        Args:
            price_data: DataFrame with close prices
            current_price: Latest closing price
        
        Returns:
            Dict with moving average analysis results
        """
        logger.info("Analyzing moving averages...")
        logger.info(f"[FORENSIC] === SMA CALCULATION START ===")
        
        try:
            close_prices = price_data['close']
            logger.info(f"[FORENSIC] Close prices for SMA: {len(close_prices)} rows")
            
            # Calculate SMAs
            logger.info(f"[FORENSIC] Computing 50-day SMA...")
            sma_50 = close_prices.rolling(window=50).mean()
            logger.info(f"[FORENSIC] Computing 200-day SMA...")
            sma_200 = close_prices.rolling(window=200).mean()
            
            # Get latest values
            latest_sma_50 = sma_50.iloc[-1] if not pd.isna(sma_50.iloc[-1]) else None
            latest_sma_200 = sma_200.iloc[-1] if not pd.isna(sma_200.iloc[-1]) else None
            
            sma_50_str = f"{latest_sma_50:.2f}" if latest_sma_50 is not None else "NaN"
            sma_200_str = f"{latest_sma_200:.2f}" if latest_sma_200 is not None else "NaN"
            logger.info(f"[FORENSIC] SMA-50: {sma_50_str}")
            logger.info(f"[FORENSIC] SMA-200: {sma_200_str}")
            logger.info(f"[FORENSIC] SMA NaN counts: 50-day={sma_50.isna().sum()}, 200-day={sma_200.isna().sum()}")
            
            # Determine confidence based on data availability
            total_days = len(close_prices)
            if total_days >= 200 and latest_sma_50 is not None and latest_sma_200 is not None:
                confidence_level = 'high'
                confidence_note = f"Based on {total_days} days of price data"
            elif total_days >= 50 and latest_sma_50 is not None:
                confidence_level = 'medium'
                confidence_note = f"200-day SMA unavailable; based on {total_days} days"
            else:
                confidence_level = 'low'
                confidence_note = f"Insufficient data ({total_days} days); requires 50+ days"
            
            # Determine MA regime
            if latest_sma_50 is not None and latest_sma_200 is not None:
                if latest_sma_50 > latest_sma_200:
                    ma_regime = 'bullish'
                    ma_regime_explanation = "50-day SMA is above 200-day SMA (Golden Cross configuration)"
                elif latest_sma_50 < latest_sma_200:
                    ma_regime = 'bearish'
                    ma_regime_explanation = "50-day SMA is below 200-day SMA (Death Cross configuration)"
                else:
                    ma_regime = 'neutral'
                    ma_regime_explanation = "50-day and 200-day SMAs are aligned"
            elif latest_sma_50 is not None:
                ma_regime = 'neutral'
                ma_regime_explanation = "Only 50-day SMA available; cannot determine full MA alignment"
            else:
                ma_regime = 'unavailable'
                ma_regime_explanation = "Insufficient data for moving average calculations"
            
            # Compare current price to SMAs
            price_vs_ma = []
            if latest_sma_50 is not None:
                diff_50 = ((current_price - latest_sma_50) / latest_sma_50) * 100
                position_50 = "above" if current_price > latest_sma_50 else "below"
                price_vs_ma.append(f"Current price is {abs(diff_50):.2f}% {position_50} the 50-day SMA")
            
            if latest_sma_200 is not None:
                diff_200 = ((current_price - latest_sma_200) / latest_sma_200) * 100
                position_200 = "above" if current_price > latest_sma_200 else "below"
                price_vs_ma.append(f"Current price is {abs(diff_200):.2f}% {position_200} the 200-day SMA")
            
            # Build explanation
            explanation_parts = []
            if latest_sma_50 is not None:
                explanation_parts.append(f"50-day SMA: ₹{latest_sma_50:.2f}")
            if latest_sma_200 is not None:
                explanation_parts.append(f"200-day SMA: ₹{latest_sma_200:.2f}")
            
            if price_vs_ma:
                explanation_parts.extend(price_vs_ma)
            
            explanation_parts.append(ma_regime_explanation)
            explanation_parts.append(confidence_note)
            
            explanation = ". ".join(explanation_parts) + "."
            
            return {
                'indicator_name': 'Moving Averages',
                'computed_values': {
                    'sma_50': round(latest_sma_50, 2) if latest_sma_50 is not None else None,
                    'sma_200': round(latest_sma_200, 2) if latest_sma_200 is not None else None,
                    'current_price': round(current_price, 2)
                },
                'regime': ma_regime,
                'confidence_level': confidence_level,
                'explanation': explanation,
                'data_used': {
                    'total_days': total_days,
                    'sma_50_available': latest_sma_50 is not None,
                    'sma_200_available': latest_sma_200 is not None
                }
            }
        
        except Exception as e:
            logger.error(f"Error analyzing moving averages: {e}", exc_info=True)
            logger.error(f"[FORENSIC] SMA EXCEPTION: {type(e).__name__}: {str(e)}")
            return None
    
    def _analyze_rsi(self, price_data: pd.DataFrame, current_price: float) -> Optional[Dict[str, Any]]:
        """
        Analyze RSI (14-period Relative Strength Index).
        
        Args:
            price_data: DataFrame with close prices
            current_price: Latest closing price
        
        Returns:
            Dict with RSI analysis results
        """
        logger.info("Analyzing RSI...")
        logger.info(f"[FORENSIC] === RSI CALCULATION START ===")
        
        try:
            close_prices = price_data['close']
            logger.info(f"[FORENSIC] Close prices for RSI: {len(close_prices)} rows")
            
            # Calculate RSI
            period = 14
            logger.info(f"[FORENSIC] Computing {period}-period RSI...")
            rsi_values = self._calculate_rsi(close_prices, period)
            
            if rsi_values is None or len(rsi_values) == 0:
                logger.warning("RSI calculation returned no values")
                logger.warning(f"[FORENSIC] RSI returned None or empty")
                return None
            
            # Get latest RSI
            latest_rsi = rsi_values.iloc[-1] if not pd.isna(rsi_values.iloc[-1]) else None
            
            rsi_str = f"{latest_rsi:.2f}" if latest_rsi is not None else "NaN"
            rsi_valid = (0 <= latest_rsi <= 100) if latest_rsi is not None else False
            logger.info(f"[FORENSIC] RSI value: {rsi_str}")
            logger.info(f"[FORENSIC] RSI series NaN count: {rsi_values.isna().sum()}")
            logger.info(f"[FORENSIC] RSI in valid range [0, 100]: {rsi_valid}")
            
            if latest_rsi is None:
                confidence_level = 'low'
                rsi_regime = 'unavailable'
                explanation = f"Insufficient data for RSI calculation. Requires at least {period + 1} days of price data."
                
                return {
                    'indicator_name': 'RSI (14-period)',
                    'computed_values': {
                        'rsi': None,
                        'period': period
                    },
                    'regime': rsi_regime,
                    'confidence_level': confidence_level,
                    'explanation': explanation,
                    'data_used': {
                        'total_days': len(close_prices),
                        'rsi_available': False
                    }
                }
            
            # Determine RSI regime
            if latest_rsi > 60:
                rsi_regime = 'bullish'
                regime_interpretation = "bullish momentum (RSI > 60)"
            elif latest_rsi < 40:
                rsi_regime = 'bearish'
                regime_interpretation = "bearish momentum (RSI < 40)"
            else:
                rsi_regime = 'neutral'
                regime_interpretation = "neutral momentum (RSI between 40-60)"
            
            # Determine overbought/oversold
            if latest_rsi >= 70:
                condition = "overbought"
                condition_note = "which may indicate potential exhaustion"
            elif latest_rsi <= 30:
                condition = "oversold"
                condition_note = "which may indicate potential exhaustion"
            else:
                condition = None
                condition_note = None
            
            # Confidence level
            total_days = len(close_prices)
            if total_days >= period + 20:
                confidence_level = 'high'
                confidence_note = f"Based on {total_days} days of price data"
            elif total_days >= period + 1:
                confidence_level = 'medium'
                confidence_note = f"Based on {total_days} days; more data recommended"
            else:
                confidence_level = 'low'
                confidence_note = f"Insufficient data ({total_days} days)"
            
            # Build explanation
            explanation_parts = [
                f"Current RSI: {latest_rsi:.2f}",
                f"Indicates {regime_interpretation}"
            ]
            
            if condition:
                explanation_parts.append(f"The stock is currently {condition}, {condition_note}")
            
            explanation_parts.append(confidence_note)
            
            explanation = ". ".join(explanation_parts) + "."
            
            return {
                'indicator_name': 'RSI (14-period)',
                'computed_values': {
                    'rsi': round(latest_rsi, 2),
                    'period': period
                },
                'regime': rsi_regime,
                'confidence_level': confidence_level,
                'explanation': explanation,
                'data_used': {
                    'total_days': total_days,
                    'rsi_available': True,
                    'condition': condition if condition else 'normal'
                }
            }
        
        except Exception as e:
            logger.error(f"Error analyzing RSI: {e}", exc_info=True)
            logger.error(f"[FORENSIC] RSI EXCEPTION: {type(e).__name__}: {str(e)}")
            return None
    
    def _calculate_rsi(self, prices: pd.Series, period: int = 14) -> Optional[pd.Series]:
        """
        Calculate RSI (Relative Strength Index).
        
        Args:
            prices: Series of closing prices
            period: RSI period (default 14)
        
        Returns:
            Series of RSI values
        """
        if len(prices) < period + 1:
            logger.warning(f"Insufficient data for RSI: need {period + 1}, have {len(prices)}")
            return None
        
        # Calculate price changes
        delta = prices.diff()
        
        # Separate gains and losses
        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)
        
        # Calculate average gains and losses (using SMA for first value, then EMA)
        avg_gain = gain.rolling(window=period).mean()
        avg_loss = loss.rolling(window=period).mean()
        
        # Calculate RS and RSI
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    def _analyze_trend(
        self,
        price_data: pd.DataFrame,
        current_price: float,
        ma_result: Optional[Dict[str, Any]],
        rsi_result: Optional[Dict[str, Any]]
    ) -> Optional[Dict[str, Any]]:
        """
        Analyze overall trend based on price structure and MA alignment.
        
        Args:
            price_data: DataFrame with price data
            current_price: Latest closing price
            ma_result: Moving average analysis results
            rsi_result: RSI analysis results
        
        Returns:
            Dict with trend analysis results
        """
        logger.info("Analyzing trend...")
        logger.info(f"[FORENSIC] === TREND CALCULATION START ===")
        
        try:
            close_prices = price_data['close']
            logger.info(f"[FORENSIC] Close prices for trend: {len(close_prices)} rows")
            total_days = len(close_prices)
            
            if total_days < 20:
                return {
                    'indicator_name': 'Trend Assessment',
                    'computed_values': {
                        'trend_direction': 'unavailable'
                    },
                    'regime': 'unavailable',
                    'confidence_level': 'low',
                    'explanation': f"Insufficient data for trend analysis. Requires at least 20 days of price data, have {total_days} days.",
                    'data_used': {
                        'total_days': total_days
                    }
                }
            
            # Calculate price changes over different periods
            price_1d_ago = close_prices.iloc[-2] if len(close_prices) >= 2 else current_price
            price_5d_ago = close_prices.iloc[-6] if len(close_prices) >= 6 else None
            price_20d_ago = close_prices.iloc[-21] if len(close_prices) >= 21 else None
            
            # Calculate percentage changes
            change_1d = ((current_price - price_1d_ago) / price_1d_ago * 100) if price_1d_ago != current_price else 0
            change_5d = ((current_price - price_5d_ago) / price_5d_ago * 100) if price_5d_ago is not None else None
            change_20d = ((current_price - price_20d_ago) / price_20d_ago * 100) if price_20d_ago is not None else None
            
            # Determine trend direction
            trend_signals = []
            
            # Signal 1: Price structure (short-term vs medium-term)
            if change_5d is not None and change_20d is not None:
                if change_5d > 0 and change_20d > 0:
                    trend_signals.append('up')
                elif change_5d < 0 and change_20d < 0:
                    trend_signals.append('down')
                else:
                    trend_signals.append('mixed')
            
            # Signal 2: MA alignment (if available)
            if ma_result and ma_result['regime'] == 'bullish':
                trend_signals.append('up')
            elif ma_result and ma_result['regime'] == 'bearish':
                trend_signals.append('down')
            
            # Signal 3: Price vs 50-day SMA (if available)
            if ma_result and ma_result['computed_values'].get('sma_50'):
                sma_50 = ma_result['computed_values']['sma_50']
                if current_price > sma_50:
                    trend_signals.append('up')
                elif current_price < sma_50:
                    trend_signals.append('down')
            
            # Determine overall trend
            if not trend_signals:
                trend_direction = 'sideways'
                trend_explanation = "Insufficient technical signals to determine clear trend direction"
            else:
                up_signals = trend_signals.count('up')
                down_signals = trend_signals.count('down')
                
                if up_signals > down_signals:
                    trend_direction = 'uptrend'
                    trend_explanation = f"Price structure and technical indicators suggest upward movement ({up_signals}/{len(trend_signals)} bullish signals)"
                elif down_signals > up_signals:
                    trend_direction = 'downtrend'
                    trend_explanation = f"Price structure and technical indicators suggest downward movement ({down_signals}/{len(trend_signals)} bearish signals)"
                else:
                    trend_direction = 'sideways'
                    trend_explanation = "Mixed technical signals; price consolidating"
            
            # Determine confidence
            if len(trend_signals) >= 3 and ma_result and ma_result['confidence_level'] == 'high':
                confidence_level = 'high'
                confidence_note = "Multiple confirming technical signals"
            elif len(trend_signals) >= 2:
                confidence_level = 'medium'
                confidence_note = "Some confirming technical signals"
            else:
                confidence_level = 'low'
                confidence_note = "Limited technical confirmation"
            
            # Build detailed explanation
            explanation_parts = [f"Trend Direction: {trend_direction.upper()}"]
            
            # Add price change context
            if change_1d is not None:
                explanation_parts.append(f"1-day change: {change_1d:+.2f}%")
            if change_5d is not None:
                explanation_parts.append(f"5-day change: {change_5d:+.2f}%")
            if change_20d is not None:
                explanation_parts.append(f"20-day change: {change_20d:+.2f}%")
            
            explanation_parts.append(trend_explanation)
            explanation_parts.append(confidence_note)
            
            explanation = ". ".join(explanation_parts) + "."
            
            return {
                'indicator_name': 'Trend Assessment',
                'computed_values': {
                    'trend_direction': trend_direction,
                    'change_1d': round(change_1d, 2) if change_1d is not None else None,
                    'change_5d': round(change_5d, 2) if change_5d is not None else None,
                    'change_20d': round(change_20d, 2) if change_20d is not None else None
                },
                'regime': trend_direction,
                'confidence_level': confidence_level,
                'explanation': explanation,
                'data_used': {
                    'total_days': total_days,
                    'trend_signals': len(trend_signals)
                }
            }
        
        except Exception as e:
            logger.error(f"Error analyzing trend: {e}", exc_info=True)
            logger.error(f"[FORENSIC] TREND EXCEPTION: {type(e).__name__}: {str(e)}")
            return None
    
    def _generate_summary(
        self,
        ticker: str,
        metric_results: List[Dict[str, Any]],
        current_price: float
    ) -> Dict[str, Any]:
        """
        Generate overall technical analysis summary.
        
        Args:
            ticker: Stock ticker symbol
            metric_results: List of all metric analysis results
            current_price: Current stock price
        
        Returns:
            Dict with summary information
        """
        logger.info("Generating technical analysis summary...")
        
        if not metric_results:
            return {
                'overall_technical_state': f"Insufficient data available for {ticker} to perform technical analysis.",
                'key_observations': [],
                'data_availability': {
                    'note': 'Technical analysis requires price history data.'
                }
            }
        
        # Extract regimes
        ma_regime = None
        rsi_regime = None
        trend_regime = None
        
        for metric in metric_results:
            if metric['indicator_name'] == 'Moving Averages':
                ma_regime = metric['regime']
            elif metric['indicator_name'] == 'RSI (14-period)':
                rsi_regime = metric['regime']
            elif metric['indicator_name'] == 'Trend Assessment':
                trend_regime = metric['regime']
        
        # Build key observations
        key_observations = []
        
        # Observation 1: Trend
        if trend_regime and trend_regime != 'unavailable':
            if trend_regime == 'uptrend':
                key_observations.append("Price is in an uptrend based on technical indicators")
            elif trend_regime == 'downtrend':
                key_observations.append("Price is in a downtrend based on technical indicators")
            else:
                key_observations.append("Price is moving sideways with no clear trend")
        
        # Observation 2: Moving averages
        if ma_regime and ma_regime != 'unavailable':
            if ma_regime == 'bullish':
                key_observations.append("Moving averages are in bullish alignment (Golden Cross)")
            elif ma_regime == 'bearish':
                key_observations.append("Moving averages are in bearish alignment (Death Cross)")
        
        # Observation 3: RSI momentum
        if rsi_regime and rsi_regime != 'unavailable':
            if rsi_regime == 'bullish':
                key_observations.append("RSI indicates bullish momentum")
            elif rsi_regime == 'bearish':
                key_observations.append("RSI indicates bearish momentum")
            else:
                key_observations.append("RSI is in neutral territory")
        
        # Build overall state narrative
        if not key_observations:
            overall_state = f"Limited technical data available for {ticker}. Analysis requires more price history."
        else:
            # Determine overall technical posture
            bullish_count = sum(1 for obs in key_observations if 'bullish' in obs.lower() or 'uptrend' in obs.lower())
            bearish_count = sum(1 for obs in key_observations if 'bearish' in obs.lower() or 'downtrend' in obs.lower())
            
            if bullish_count > bearish_count:
                posture = "showing bullish technical characteristics"
            elif bearish_count > bullish_count:
                posture = "showing bearish technical characteristics"
            else:
                posture = "showing mixed or neutral technical characteristics"
            
            overall_state = f"{ticker} is currently {posture} based on available technical indicators. "
            overall_state += "This analysis is educational and does not constitute trading advice."
        
        # Data availability note
        available_indicators = len([m for m in metric_results if m['regime'] != 'unavailable'])
        total_indicators = len(metric_results)
        
        data_availability_note = f"{available_indicators} of {total_indicators} technical indicators successfully computed."
        
        return {
            'overall_technical_state': overall_state,
            'key_observations': key_observations,
            'data_availability': {
                'note': data_availability_note,
                'indicators_available': available_indicators,
                'indicators_total': total_indicators
            }
        }
    
    def _empty_results(self, ticker: str, reason: str) -> Dict[str, Any]:
        """
        Generate empty results structure with reason.
        
        Args:
            ticker: Stock ticker symbol
            reason: Reason for empty results
        
        Returns:
            Dict with empty results structure
        """
        logger.warning(f"Returning empty results for {ticker}: {reason}")
        
        return {
            'metric_results': [],
            'summary': {
                'overall_technical_state': f"Unable to perform technical analysis for {ticker}. {reason}",
                'key_observations': [],
                'data_availability': {
                    'note': reason
                }
            }
        }


# Convenience function for standalone usage
def analyze_technical(snapshot, metric_weights: Optional[Dict[str, float]] = None) -> Dict[str, Any]:
    """
    Convenience function to analyze technical indicators from a snapshot.
    
    Args:
        snapshot: DataSnapshot instance
        metric_weights: Optional weights for technical metrics
    
    Returns:
        Dict with technical analysis results
    """
    analyzer = TechnicalAnalyzer()
    return analyzer.analyze(snapshot, metric_weights)


if __name__ == "__main__":
    """
    Example usage of TechnicalAnalyzer.
    """
    print("EquityLab Technical Analyzer")
    print("=" * 50)
    print("\nThis service performs explainable technical analysis.")
    print("\nUsage:")
    print("  from app.services.technical_analyzer import analyze_technical")
    print("  from app.services.data_normalizer import normalize_stock_data")
    print("  from app.services.data_fetcher import fetch_stock_data")
    print()
    print("  # Fetch and normalize data")
    print("  raw_data = fetch_stock_data('RELIANCE.NS')")
    print("  snapshot = normalize_stock_data(raw_data)")
    print()
    print("  # Analyze technical indicators")
    print("  results = analyze_technical(snapshot)")
    print()
    print("  # Access results")
    print("  print(results['summary']['overall_technical_state'])")
    print("  for indicator in results['metric_results']:")
    print("      print(f\"{indicator['indicator_name']}: {indicator['regime']}\")")
    print()
    print("Indicators Computed:")
    print("  - Moving Averages (50-day and 200-day SMA)")
    print("  - RSI (14-period Relative Strength Index)")
    print("  - Trend Assessment (uptrend/downtrend/sideways)")
    print()
    print("Design Philosophy:")
    print("  - Explain what the chart is saying, not what to do")
    print("  - No buy/sell signals or price predictions")
    print("  - Deterministic, analyst-style reasoning")
    print("  - Educational transparency")
