"""
EquityLab Insight Attribution Engine

A service that explains WHY fundamental analysis arrived at its conclusions
by attributing impact to individual metrics.

This is the reasoning layer that makes EquityLab's analysis educational
by showing which metrics drive the overall assessment and why.

Dependencies:
    - logging: Activity tracking
"""

import logging
from typing import Dict, List, Any


# Configure logging
logger = logging.getLogger(__name__)


class InsightAttributor:
    """
    Service class for attributing analysis insights to individual metrics.
    
    Supports both fundamental and technical analysis attribution:
    - Fundamental: Attributes impact to financial metrics (ROE, Revenue Growth, etc.)
    - Technical: Attributes impact to technical indicators (MA, RSI, Trend)
    """
    
    # Default base weights for technical indicators
    TECHNICAL_BASE_WEIGHTS = {
        'Moving Averages': 70,
        'Trend Assessment': 80,
        'RSI (14-period)': 60,
        'RSI': 60,  # Alternate name
    }
    
    def __init__(self):
        """Initialize the InsightAttributor service."""
        logger.info("InsightAttributor service initialized")
    
    def attribute_insights(self, fundamental_results: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze fundamental results and attribute insights to individual metrics.
        
        Args:
            fundamental_results (Dict[str, Any]): Output from FundamentalAnalyzer
                Expected structure:
                {
                    'ticker': str,
                    'company_name': str,
                    'metric_results': List[Dict],
                    'summary': Dict
                }
        
        Returns:
            Dict[str, Any]: Attribution analysis containing:
                - driver_breakdown: Ranked list with impact scores
                - primary_drivers: High positive impact metrics
                - secondary_contributors: Moderate impact metrics
                - drag_factors: Negative impact metrics
                - attribution_summary: Analyst-style paragraph
        """
        logger.info("Starting insight attribution analysis")
        
        ticker = fundamental_results.get('ticker', 'Unknown')
        company_name = fundamental_results.get('company_name', 'this company')
        metric_results = fundamental_results.get('metric_results', [])
        
        if not metric_results:
            logger.warning("No metrics available for attribution")
            return self._create_empty_attribution(ticker, company_name)
        
        # Compute impact scores for each metric
        scored_metrics = []
        for metric in metric_results:
            impact_analysis = self._compute_impact_score(metric)
            scored_metrics.append(impact_analysis)
        
        # Sort by absolute impact score (descending)
        scored_metrics.sort(key=lambda x: abs(x['impact_score']), reverse=True)
        
        # Classify metrics
        primary_drivers = []
        secondary_contributors = []
        drag_factors = []
        
        for metric in scored_metrics:
            impact = metric['impact_score']
            
            if impact >= 60:  # High positive impact
                primary_drivers.append(self._create_driver_entry(metric, 'primary'))
            elif impact >= 30:  # Moderate positive impact
                secondary_contributors.append(self._create_driver_entry(metric, 'secondary'))
            elif impact <= -30:  # Negative impact
                drag_factors.append(self._create_driver_entry(metric, 'drag'))
            # Metrics with -30 < impact < 30 are not classified (neutral impact)
        
        # Generate attribution summary
        attribution_summary = self._generate_attribution_summary(
            company_name,
            primary_drivers,
            secondary_contributors,
            drag_factors,
            scored_metrics
        )
        
        result = {
            'ticker': ticker,
            'company_name': company_name,
            'driver_breakdown': scored_metrics,
            'primary_drivers': primary_drivers,
            'secondary_contributors': secondary_contributors,
            'drag_factors': drag_factors,
            'attribution_summary': attribution_summary
        }
        
        logger.info(f"Attribution analysis complete: {len(primary_drivers)} primary drivers, "
                   f"{len(secondary_contributors)} secondary, {len(drag_factors)} drag factors")
        
        return result
    
    def _compute_impact_score(self, metric: Dict[str, Any]) -> Dict[str, Any]:
        """
        Compute an impact score for a metric based on weight, strength, and trend.
        
        Args:
            metric (Dict[str, Any]): Metric data from FundamentalAnalyzer
        
        Returns:
            Dict[str, Any]: Metric with added impact_score and impact_explanation
        """
        metric_name = metric.get('metric_name', 'Unknown Metric')
        weight_applied = metric.get('weight_applied', 0)
        computed_value = metric.get('computed_value')
        trend_direction = metric.get('trend_direction', 'unavailable')
        confidence_level = metric.get('confidence_level', 'low')
        
        # If metric is unavailable, impact is zero
        if computed_value is None or trend_direction == 'unavailable':
            return {
                **metric,
                'impact_score': 0,
                'impact_explanation': 'Metric unavailable - no impact on analysis',
                'metric_strength': 'neutral'
            }
        
        # Step 1: Assess metric strength (positive/neutral/negative)
        metric_strength = self._assess_metric_strength(metric_name, computed_value)
        
        # Step 2: Calculate base impact from weight and strength
        # Strength: positive = 1.0, neutral = 0.0, negative = -1.0
        strength_multiplier = {
            'positive': 1.0,
            'neutral': 0.0,
            'negative': -1.0
        }[metric_strength]
        
        base_impact = weight_applied * strength_multiplier
        
        # Step 3: Apply trend modifier
        # Improving trend amplifies positive impact or reduces negative impact
        # Declining trend amplifies negative impact or reduces positive impact
        trend_modifier = {
            'improving': 1.2,   # +20% boost
            'stable': 1.0,      # No change
            'declining': 0.8,   # -20% penalty
            'unavailable': 1.0
        }[trend_direction]
        
        impact_score = base_impact * trend_modifier
        
        # Step 4: Apply confidence adjustment (reduce impact for low confidence)
        confidence_adjustment = {
            'high': 1.0,
            'medium': 0.9,   # -10%
            'low': 0.7       # -30%
        }[confidence_level]
        
        impact_score *= confidence_adjustment
        
        # Step 5: Generate impact explanation
        impact_explanation = self._generate_impact_explanation(
            metric_name,
            weight_applied,
            metric_strength,
            trend_direction,
            confidence_level,
            impact_score
        )
        
        return {
            **metric,
            'impact_score': round(impact_score, 1),
            'impact_explanation': impact_explanation,
            'metric_strength': metric_strength
        }
    
    def attribute_technical_insights(self, technical_results: Dict[str, Any], metric_weights: Dict[str, float] = None) -> Dict[str, Any]:
        """
        Analyze technical results and attribute insights to individual indicators.
        
        Args:
            technical_results (Dict[str, Any]): Output from TechnicalAnalyzer
                Expected structure:
                {
                    'ticker': str,
                    'company_name': str,
                    'metric_results': List[Dict],  # Technical indicators
                    'summary': Dict
                }
            metric_weights (Dict[str, float], optional): User-provided weights for technical indicators
        
        Returns:
            Dict[str, Any]: Attribution analysis containing:
                - driver_breakdown: Ranked list with impact scores
                - primary_drivers: High positive impact indicators
                - secondary_contributors: Moderate impact indicators
                - drag_factors: Negative impact indicators
                - attribution_summary: Analyst-style paragraph
        """
        logger.info("Starting technical attribution analysis")
        
        ticker = technical_results.get('ticker', 'Unknown')
        company_name = technical_results.get('company_name', 'this stock')
        metric_results = technical_results.get('metric_results', [])
        
        if not metric_results:
            logger.warning("No technical indicators available for attribution")
            return self._create_empty_attribution(ticker, company_name)
        
        # Compute impact scores for each technical indicator
        scored_indicators = []
        for indicator in metric_results:
            impact_analysis = self._compute_technical_impact_score(indicator, metric_weights)
            scored_indicators.append(impact_analysis)
        
        # Sort by absolute impact score (descending)
        scored_indicators.sort(key=lambda x: abs(x['impact_score']), reverse=True)
        
        # Classify indicators using same thresholds as fundamental
        primary_drivers = []
        secondary_contributors = []
        drag_factors = []
        
        for indicator in scored_indicators:
            impact = indicator['impact_score']
            
            if impact >= 60:  # High positive impact
                primary_drivers.append(self._create_driver_entry(indicator, 'primary'))
            elif impact >= 30:  # Moderate positive impact
                secondary_contributors.append(self._create_driver_entry(indicator, 'secondary'))
            elif impact <= -30:  # Negative impact
                drag_factors.append(self._create_driver_entry(indicator, 'drag'))
        
        # Generate technical attribution summary
        attribution_summary = self._generate_technical_attribution_summary(
            company_name,
            primary_drivers,
            secondary_contributors,
            drag_factors,
            scored_indicators
        )
        
        result = {
            'ticker': ticker,
            'company_name': company_name,
            'driver_breakdown': scored_indicators,
            'primary_drivers': primary_drivers,
            'secondary_contributors': secondary_contributors,
            'drag_factors': drag_factors,
            'attribution_summary': attribution_summary
        }
        
        logger.info(f"Technical attribution complete: {len(primary_drivers)} primary drivers, "
                   f"{len(secondary_contributors)} secondary, {len(drag_factors)} drag factors")
        
        return result
    
    def _compute_technical_impact_score(self, indicator: Dict[str, Any], metric_weights: Dict[str, float] = None) -> Dict[str, Any]:
        """
        Compute an impact score for a technical indicator based on regime and confidence.
        
        Uses regime (bullish/bearish/neutral) rather than computed values.
        
        Args:
            indicator (Dict[str, Any]): Indicator data from TechnicalAnalyzer
            metric_weights (Dict[str, float], optional): User-provided weights
        
        Returns:
            Dict[str, Any]: Indicator with added impact_score and impact_explanation
        """
        indicator_name = indicator.get('indicator_name', 'Unknown Indicator')
        regime = indicator.get('regime', 'neutral')
        confidence_level = indicator.get('confidence_level', 'low')
        
        # Get base weight for this indicator
        base_weight = self.TECHNICAL_BASE_WEIGHTS.get(indicator_name, 50)
        
        # Override with user weight if provided
        if metric_weights:
            for key, weight in metric_weights.items():
                if key.lower() in indicator_name.lower():
                    base_weight = weight
                    break
        
        # Map regime to strength multiplier
        # Bullish/Bearish are strong signals, neutral is zero impact
        if regime == 'bullish':
            strength_multiplier = 1.0
            signal_type = "positive"
        elif regime == 'bearish':
            strength_multiplier = -1.0
            signal_type = "negative"
        elif regime == 'neutral':
            strength_multiplier = 0.0
            signal_type = "neutral"
        else:  # unavailable
            strength_multiplier = 0.0
            signal_type = "unavailable"
        
        # Calculate base impact
        base_impact = base_weight * strength_multiplier
        
        # Apply confidence adjustment
        confidence_adjustment = {
            'high': 1.0,
            'medium': 0.85,   # -15%
            'low': 0.65       # -35%
        }[confidence_level]
        
        impact_score = base_impact * confidence_adjustment
        
        # Generate educational explanation focusing on interpretation
        impact_explanation = self._generate_technical_reasoning(
            indicator_name,
            regime,
            base_weight,
            confidence_level,
            impact_score
        )
        
        return {
            **indicator,
            'indicator_name': indicator_name,
            'metric_name': indicator_name,  # For compatibility with _create_driver_entry
            'regime': regime,
            'weight_applied': base_weight,
            'confidence_level': confidence_level,
            'impact_score': round(impact_score, 1),
            'impact_explanation': impact_explanation,
            'signal_type': signal_type
        }
    
    def _generate_technical_reasoning(
        self,
        indicator_name: str,
        regime: str,
        weight: float,
        confidence: str,
        impact_score: float
    ) -> str:
        """
        Generate educational reasoning for technical indicator impact.
        
        Focuses on what the indicator means and why it matters, not calculation.
        
        Args:
            indicator_name: Name of the indicator
            regime: Current regime (bullish/bearish/neutral/unavailable)
            weight: Weight assigned to this indicator
            confidence: Confidence level (high/medium/low)
            impact_score: Calculated impact score
        
        Returns:
            str: Educational explanation
        """
        if regime == 'unavailable':
            return f"{indicator_name} cannot be calculated due to insufficient data (need 50+ days of price history)."
        
        # Start with regime interpretation
        reasoning = ""
        
        if 'Moving Average' in indicator_name:
            if regime == 'bullish':
                reasoning = "📈 **Golden Cross pattern**: The 50-day moving average is above the 200-day, indicating the short-term trend is currently higher than the long-term. This is traditionally used by analysts to identify phases of trend acceleration."
            elif regime == 'bearish':
                reasoning = "📉 **Death Cross pattern**: The 50-day moving average is below the 200-day, indicating the short-term trend is currently lower than the long-term. This is traditionally used by analysts to identify phases of trend deceleration."
            else:
                reasoning = "➡️ **Neutral alignment**: The 50-day and 200-day moving averages are closely aligned, suggesting the stock is in consolidation without clear directional bias."
        
        elif 'RSI' in indicator_name:
            if regime == 'bullish':
                reasoning = "✅ **Healthy momentum**: RSI is in the 40-60 range, showing balanced buying pressure without reaching historical extreme levels. This reflects a period of price appreciation that hasn't yet exhausted its relative strength."
            elif regime == 'bearish':
                reasoning = "⚠️ **Oversold territory**: RSI has dropped below 30, indicating that recent selling has been statistically significant compared to its recent history. This identifies a phase where price has moved quickly relative to its average."
            else:
                reasoning = "➡️ **Balanced momentum**: RSI is in the neutral zone (30-70), showing equal buying and selling pressure without extreme conditions."
        
        elif 'Trend' in indicator_name:
            if regime == 'bullish':
                reasoning = "📊 **Uptrend established**: Recent price action shows a clear pattern of higher highs and higher lows, reflecting a historical sequence where market participants have been active at increasing price levels."
            elif regime == 'bearish':
                reasoning = "📊 **Downtrend established**: Recent price action shows a pattern of lower highs and lower lows, reflecting a historical sequence where market participants have been active at decreasing price levels."
            else:
                reasoning = "📊 **Sideways movement**: Price is moving within a range without establishing a clear trend, suggesting market indecision."
        
        # Add weight context
        if weight >= 70:
            reasoning += f" | **High priority** (weight: {weight:.0f})"
        elif weight >= 40:
            reasoning += f" | **Moderate priority** (weight: {weight:.0f})"
        
        # Add confidence caveat
        if confidence == 'low':
            reasoning += f" | ⚠️ **Low confidence** - limited data reduces reliability"
        elif confidence == 'medium':
            reasoning += f" | **Medium confidence** - some data limitations"
        
        return reasoning
    
    def _assess_metric_strength(self, metric_name: str, computed_value: float) -> str:
        """
        Assess whether a metric's value is positive, neutral, or negative.
        
        Args:
            metric_name (str): Name of the metric
            computed_value (float): The computed metric value
        
        Returns:
            str: 'positive', 'neutral', or 'negative'
        """
        # ROE (Return on Equity)
        if 'ROE' in metric_name or 'Return on Equity' in metric_name:
            if computed_value > 15:
                return 'positive'
            elif computed_value > 10:
                return 'neutral'
            else:
                return 'negative'
        
        # Revenue Growth
        if 'Revenue Growth' in metric_name:
            if computed_value > 10:
                return 'positive'
            elif computed_value > 3:
                return 'neutral'
            else:
                return 'negative'
        
        # Debt-to-Equity (lower is better)
        if 'Debt' in metric_name and 'Equity' in metric_name:
            if computed_value < 0.5:
                return 'positive'
            elif computed_value < 1.0:
                return 'neutral'
            else:
                return 'negative'
        
        # Default: assume positive if value > 0
        if computed_value > 0:
            return 'neutral'
        else:
            return 'negative'
    
    def _generate_impact_explanation(
        self,
        metric_name: str,
        weight: float,
        strength: str,
        trend: str,
        confidence: str,
        impact_score: float
    ) -> str:
        """
        Generate human-readable explanation for the impact score.
        
        Args:
            metric_name (str): Name of the metric
            weight (float): User-assigned weight
            strength (str): Metric strength assessment
            trend (str): Trend direction
            confidence (str): Confidence level
            impact_score (float): Calculated impact score
        
        Returns:
            str: Human-readable impact explanation
        """
        # Direction of impact
        if impact_score > 0:
            direction = "positive"
        elif impact_score < 0:
            direction = "negative"
        else:
            direction = "neutral"
        
        explanation = f"{metric_name} has a {direction} impact (score: {impact_score:.1f}). "
        
        # Weight contribution
        if weight >= 70:
            explanation += f"User assigned high priority (weight: {weight:.0f}). "
        elif weight >= 40:
            explanation += f"User assigned moderate priority (weight: {weight:.0f}). "
        else:
            explanation += f"User assigned low priority (weight: {weight:.0f}). "
        
        # Strength assessment
        if strength == 'positive':
            explanation += "Metric shows strong performance. "
        elif strength == 'negative':
            explanation += "Metric shows weak performance. "
        else:
            explanation += "Metric shows acceptable performance. "
        
        # Trend amplification
        if trend == 'improving':
            explanation += "Improving trend amplifies positive impact. "
        elif trend == 'declining':
            explanation += "Declining trend creates additional concern. "
        
        # Confidence caveat
        if confidence == 'low':
            explanation += "Low data confidence reduces impact weight. "
        elif confidence == 'medium':
            explanation += "Moderate data confidence. "
        
        return explanation.strip()
    
    def _create_driver_entry(self, metric: Dict[str, Any], classification: str) -> Dict[str, Any]:
        """
        Create a structured entry for a driver/contributor/drag factor.
        
        Args:
            metric (Dict[str, Any]): Scored metric data
            classification (str): 'primary', 'secondary', or 'drag'
        
        Returns:
            Dict[str, Any]: Driver entry with metric details and reasoning
        """
        entry = {
            'metric_name': metric.get('metric_name'),
            'impact_score': metric.get('impact_score'),
            'computed_value': metric.get('computed_value'),
            'unit': metric.get('unit'),
            'trend_direction': metric.get('trend_direction'),
            'confidence_level': metric.get('confidence_level'),
            'metric_strength': metric.get('metric_strength'),
            'weight_applied': metric.get('weight_applied'),
            'reasoning': metric.get('impact_explanation'),
            'classification': classification
        }
        
        # Add technical-specific fields if they exist
        if 'indicator_name' in metric:
            entry['indicator_name'] = metric['indicator_name']
        if 'regime' in metric:
            entry['regime'] = metric['regime']
        
        return entry
    
    def _generate_attribution_summary(
        self,
        company_name: str,
        primary_drivers: List[Dict],
        secondary_contributors: List[Dict],
        drag_factors: List[Dict],
        all_metrics: List[Dict]
    ) -> str:
        """
        Generate an analyst-style attribution summary paragraph.
        
        Args:
            company_name (str): Company name
            primary_drivers (List[Dict]): Primary driver metrics
            secondary_contributors (List[Dict]): Secondary contributor metrics
            drag_factors (List[Dict]): Drag factor metrics
            all_metrics (List[Dict]): All scored metrics
        
        Returns:
            str: Attribution summary paragraph
        """
        summary = f"Analysis of {company_name} reveals "
        
        # Total positive and negative impact
        total_positive = sum(m['impact_score'] for m in all_metrics if m['impact_score'] > 0)
        total_negative = sum(m['impact_score'] for m in all_metrics if m['impact_score'] < 0)
        net_impact = total_positive + total_negative
        
        # Overall assessment
        if net_impact > 50:
            summary += "strong fundamental characteristics driven primarily by "
        elif net_impact > 0:
            summary += "moderately positive fundamentals influenced by "
        elif net_impact > -50:
            summary += "mixed fundamental indicators with "
        else:
            summary += "concerning fundamental weakness primarily due to "
        
        # Primary drivers
        if primary_drivers:
            driver_names = [d['metric_name'] for d in primary_drivers[:2]]  # Top 2
            if len(driver_names) == 1:
                summary += f"{driver_names[0]}. "
            else:
                summary += f"{driver_names[0]} and {driver_names[1]}. "
        
        # Secondary contributors
        if secondary_contributors:
            summary += f"Additional support comes from {secondary_contributors[0]['metric_name']}. "
        
        # Drag factors
        if drag_factors:
            drag_names = [d['metric_name'] for d in drag_factors[:2]]
            if len(drag_names) == 1:
                summary += f"However, {drag_names[0]} presents a concern. "
            else:
                summary += f"However, concerns arise from {drag_names[0]} and {drag_names[1]}. "
        
        # Key insight
        if primary_drivers:
            top_driver = primary_drivers[0]
            summary += (f"The {top_driver['metric_name']} metric carries the highest impact "
                       f"(score: {top_driver['impact_score']:.1f}) due to its "
                       f"{top_driver['metric_strength']} performance and "
                       f"{top_driver['trend_direction']} trend.")
        
        return summary
    
    def _generate_technical_attribution_summary(
        self,
        company_name: str,
        primary_drivers: List[Dict],
        secondary_contributors: List[Dict],
        drag_factors: List[Dict],
        all_indicators: List[Dict]
    ) -> str:
        """
        Generate an educational technical attribution summary with bullet points.
        
        Focuses on interpretation over calculation, explains what indicators mean,
        and handles neutral/conflicting signals clearly.
        
        Args:
            company_name (str): Company name
            primary_drivers (List[Dict]): Primary driver indicators
            secondary_contributors (List[Dict]): Secondary contributor indicators
            drag_factors (List[Dict]): Drag factor indicators
            all_indicators (List[Dict]): All scored indicators
        
        Returns:
            str: Educational technical attribution summary
        """
        if not all_indicators:
            return (f"No technical indicators available for {company_name}. "
                   "This typically means insufficient price history (need 50+ trading days for basic indicators).")
        
        # Calculate signal composition
        total_positive = sum(i['impact_score'] for i in all_indicators if i['impact_score'] > 0)
        total_negative = sum(i['impact_score'] for i in all_indicators if i['impact_score'] < 0)
        neutral_count = sum(1 for i in all_indicators if abs(i['impact_score']) < 30)
        net_impact = total_positive + total_negative
        
        # Start with overall technical stance
        summary = f"**Technical View of {company_name}:**\n\n"
        
        # Handle different scenarios with clear explanations
        
        # CASE 1: Strong signals (either direction)
        if abs(net_impact) > 50 and primary_drivers:
            direction = "positive" if net_impact > 0 else "negative"
            summary += f"The technical picture shows **{direction} momentum**:\n\n"
            
            # Explain primary drivers
            for driver in primary_drivers[:2]:  # Top 2
                regime = driver.get('regime', 'neutral')
                indicator = driver.get('indicator_name', driver.get('metric_name', 'Unknown'))
                summary += f"• **{indicator}** ({regime}): "
                summary += self._explain_indicator_meaning(indicator, regime, driver)
                summary += "\n"
            
            # Mention counterforces if any
            if drag_factors:
                drag_name = drag_factors[0].get('indicator_name', drag_factors[0].get('metric_name', 'Unknown'))
                primary_name = primary_drivers[0].get('indicator_name', primary_drivers[0].get('metric_name', 'Unknown'))
                summary += f"\n⚠️ **Offsetting signal**: {drag_name} shows {drag_factors[0].get('regime', 'neutral')} condition, "
                summary += f"but is outweighed by the dominant {primary_name} trend.\n"
        
        # CASE 2: Mixed/conflicting signals
        elif neutral_count >= len(all_indicators) // 2 or (primary_drivers and drag_factors):
            summary += "The technical picture shows **mixed signals** - no clear directional bias:\n\n"
            
            # Explain the conflict
            if primary_drivers and drag_factors:
                primary_name = primary_drivers[0].get('indicator_name', primary_drivers[0].get('metric_name', 'Unknown'))
                drag_name = drag_factors[0].get('indicator_name', drag_factors[0].get('metric_name', 'Unknown'))
                summary += f"• **{primary_name}** suggests {primary_drivers[0].get('regime', 'neutral')} conditions\n"
                summary += f"• **{drag_name}** suggests {drag_factors[0].get('regime', 'neutral')} conditions\n"
                summary += f"\n💡 **What this means**: Different timeframes or indicator types are giving contradictory signals. "
                summary += f"This often happens during transitional phases or consolidation periods. Wait for clearer alignment before taking strong views.\n"
            else:
                # All neutral
                summary += "• All indicators are in **neutral zones** (neither clearly bullish nor bearish)\n"
                summary += f"\n💡 **What this means**: The stock is likely in a consolidation or sideways phase. "
                summary += f"Price is trading near its moving averages without strong momentum. This is common during indecision periods.\n"
        
        # CASE 3: No strong drivers (all weak/neutral)
        elif not primary_drivers and not drag_factors:
            summary += "The technical picture shows **neutral/weak signals** across all indicators:\n\n"
            
            for indicator in all_indicators:
                summary += f"• **{indicator['indicator_name']}**: {indicator.get('regime', 'neutral')} (impact score: {indicator['impact_score']:.1f})\n"
            
            summary += f"\n💡 **Why no strong signals?** "
            if neutral_count == len(all_indicators):
                summary += f"All {len(all_indicators)} indicators are in neutral ranges, suggesting the stock lacks clear directional momentum. "
                summary += f"This typically means price is consolidating or moving sideways."
            else:
                summary += f"Signal strengths are below threshold for classification. This can happen when indicators show weak conviction or are transitioning between states."
        
        # CASE 4: Moderate signals
        else:
            summary += f"The technical picture shows **moderate signals**:\n\n"
            
            if primary_drivers:
                for driver in primary_drivers:
                    indicator_name = driver.get('indicator_name', driver.get('metric_name', 'Unknown'))
                    summary += f"• **{indicator_name}** ({driver.get('regime', 'neutral')}): "
                    summary += self._explain_indicator_meaning(indicator_name, driver.get('regime'), driver)
                    summary += "\n"
            
            if secondary_contributors:
                contrib_name = secondary_contributors[0].get('indicator_name', secondary_contributors[0].get('metric_name', 'Unknown'))
                summary += f"\nAdditional support: {contrib_name} ({secondary_contributors[0].get('regime', 'neutral')})\n"
        
        return summary.strip()
    
    def _explain_indicator_meaning(self, indicator_name: str, regime: str, driver: Dict[str, Any]) -> str:
        """
        Generate educational explanation of what an indicator means.
        
        Args:
            indicator_name: Name of the technical indicator
            regime: Current regime (bullish/bearish/neutral)
            driver: Full driver dict with details
        
        Returns:
            str: Plain language explanation
        """
        if 'Moving Average' in indicator_name:
            if regime == 'bullish':
                return "Short-term price trend (50-day) is above long-term trend (200-day), suggesting upward momentum"
            elif regime == 'bearish':
                return "Short-term price trend (50-day) is below long-term trend (200-day), suggesting downward pressure"
            else:
                return "Short and long-term trends are aligned, indicating sideways movement"
        
        elif 'RSI' in indicator_name:
            if regime == 'bullish':
                return "Recent price gains are moderate and sustainable (not overheated)"
            elif regime == 'bearish':
                return "Recent selling pressure has pushed the indicator into oversold territory, which can sometimes precede bounces"
            else:
                return "Momentum is balanced between buyers and sellers"
        
        elif 'Trend' in indicator_name:
            confidence = driver.get('confidence_level', 'medium')
            if regime == 'bullish':
                return f"Price is in an uptrend with {confidence} confidence based on recent price action"
            elif regime == 'bearish':
                return f"Price is in a downtrend with {confidence} confidence based on recent price action"
            else:
                return f"Price is moving sideways without clear directional bias ({confidence} confidence)"
        
        return f"Currently showing {regime} signal"
    
    def _create_empty_attribution(self, ticker: str, company_name: str) -> Dict[str, Any]:
        """
        Create an empty attribution result when no metrics are available.
        
        Args:
            ticker (str): Stock ticker
            company_name (str): Company name
        
        Returns:
            Dict[str, Any]: Empty attribution structure
        """
        return {
            'ticker': ticker,
            'company_name': company_name,
            'driver_breakdown': [],
            'primary_drivers': [],
            'secondary_contributors': [],
            'drag_factors': [],
            'attribution_summary': (
                f"Insufficient data available to attribute insights for {company_name}. "
                "No fundamental metrics were successfully calculated."
            )
        }


# Convenience functions
def attribute_fundamental_insights(fundamental_results: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convenience function to perform fundamental insight attribution.
    
    Args:
        fundamental_results (Dict[str, Any]): Output from FundamentalAnalyzer
    
    Returns:
        Dict[str, Any]: Attribution analysis
    """
    attributor = InsightAttributor()
    return attributor.attribute_insights(fundamental_results)


def attribute_technical_insights(technical_results: Dict[str, Any], metric_weights: Dict[str, float] = None) -> Dict[str, Any]:
    """
    Convenience function to perform technical insight attribution.
    
    Args:
        technical_results (Dict[str, Any]): Output from TechnicalAnalyzer
        metric_weights (Dict[str, float], optional): User-provided weights
    
    Returns:
        Dict[str, Any]: Technical attribution analysis
    """
    attributor = InsightAttributor()
    return attributor.attribute_technical_insights(technical_results, metric_weights)


if __name__ == "__main__":
    # Example usage
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("InsightAttributor Service - Test Mode")
    print("=" * 60)
    print("\nThis service requires FundamentalAnalyzer output.")
    print("Example integration:")
    print("""
    from app.services.data import fetch_stock_data, normalize_stock_data
    from app.services.analysis import analyze_fundamentals
    from app.services.attribution import attribute_fundamental_insights
    
    # Run fundamental analysis
    raw_data = fetch_stock_data("RELIANCE.NS")
    snapshot = normalize_stock_data(raw_data)
    fundamental_results = analyze_fundamentals(snapshot, {
        'roe': 80,
        'revenue_growth': 70,
        'debt_equity': 60
    })
    
    # Attribute insights
    attribution = attribute_fundamental_insights(fundamental_results)
    
    # Display attribution
    print(attribution['attribution_summary'])
    print(f"\\nPrimary Drivers: {len(attribution['primary_drivers'])}")
    for driver in attribution['primary_drivers']:
        print(f"  - {driver['metric_name']}: {driver['impact_score']}")
        print(f"    {driver['reasoning']}")
    """)
