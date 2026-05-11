"""
Signal Alignment Engine

This service reconciles fundamental and technical analysis outputs to explain
how an analyst would interpret their relationship. It determines stance,
evaluates confidence balance, classifies alignment, and generates analyst-style
summaries without providing buy/sell/hold advice.

Design Philosophy:
- Teach how analysts resolve conflicting information
- Make judgment explicit and explainable
- Focus on educational value over trading signals
"""

import logging
from typing import Dict, Any, List, Optional

logger = logging.getLogger(__name__)


class SignalAligner:
    """
    Reconciles fundamental and technical analysis to identify signal alignment,
    conflicts, and confidence balance.
    """
    
    def __init__(self):
        """Initialize the Signal Alignment Engine."""
        logger.info("SignalAligner initialized")
    
    def align_signals(
        self,
        fundamental_analysis: Dict[str, Any],
        fundamental_attribution: Dict[str, Any],
        technical_analysis: Dict[str, Any],
        technical_attribution: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Reconcile fundamental and technical signals to determine alignment.
        
        Args:
            fundamental_analysis (Dict[str, Any]): Output from FundamentalAnalyzer
            fundamental_attribution (Dict[str, Any]): Output from InsightAttributor (fundamental)
            technical_analysis (Dict[str, Any]): Output from TechnicalAnalyzer
            technical_attribution (Dict[str, Any]): Output from InsightAttributor (technical)
        
        Returns:
            Dict[str, Any]: Alignment analysis containing:
                - fundamental_stance: bullish / neutral / bearish
                - technical_stance: bullish / neutral / bearish
                - fundamental_confidence: strength of fundamental conviction
                - technical_confidence: strength of technical conviction
                - alignment_classification: aligned_bullish / aligned_bearish / 
                  fundamental_led / technical_led / conflicted / insufficient_data
                - dominant_signals: List of strongest signals from both domains
                - conflicting_signals: List of opposing signals
                - alignment_summary: Analyst-style explanation
        """
        logger.info("Starting signal alignment analysis")
        
        # Step 1: Determine fundamental stance
        fundamental_stance = self._determine_fundamental_stance(
            fundamental_analysis, fundamental_attribution
        )
        
        # Step 2: Determine technical stance
        technical_stance = self._determine_technical_stance(
            technical_analysis, technical_attribution
        )
        
        # Step 3: Evaluate confidence levels
        fundamental_confidence = self._evaluate_fundamental_confidence(
            fundamental_analysis, fundamental_attribution
        )
        technical_confidence = self._evaluate_technical_confidence(
            technical_analysis, technical_attribution
        )
        
        # Step 4: Classify alignment
        alignment_classification = self._classify_alignment(
            fundamental_stance, technical_stance,
            fundamental_confidence, technical_confidence
        )
        
        # Step 5: Identify dominant signals
        dominant_signals = self._identify_dominant_signals(
            fundamental_attribution, technical_attribution,
            fundamental_stance, technical_stance
        )
        
        # Step 6: Identify conflicting signals
        conflicting_signals = self._identify_conflicting_signals(
            fundamental_attribution, technical_attribution,
            fundamental_stance, technical_stance
        )
        
        # Step 7: Generate alignment summary
        alignment_summary = self._generate_alignment_summary(
            fundamental_stance, technical_stance,
            fundamental_confidence, technical_confidence,
            alignment_classification,
            dominant_signals, conflicting_signals,
            fundamental_analysis.get('company_name', 'this company')
        )
        
        result = {
            'ticker': fundamental_analysis.get('ticker', 'Unknown'),
            'company_name': fundamental_analysis.get('company_name', 'this company'),
            'fundamental_stance': fundamental_stance,
            'technical_stance': technical_stance,
            'fundamental_confidence': fundamental_confidence,
            'technical_confidence': technical_confidence,
            'alignment_classification': alignment_classification,
            'dominant_signals': dominant_signals,
            'conflicting_signals': conflicting_signals,
            'alignment_summary': alignment_summary
        }
        
        logger.info(f"Signal alignment complete: {alignment_classification} "
                   f"(F: {fundamental_stance}, T: {technical_stance})")
        
        return result
    
    def _determine_fundamental_stance(
        self,
        fundamental_analysis: Dict[str, Any],
        fundamental_attribution: Dict[str, Any]
    ) -> str:
        """
        Determine overall fundamental stance: bullish, neutral, or bearish.
        
        Logic:
        - Bullish: Strong primary drivers, few drag factors
        - Bearish: Significant drag factors, weak primary drivers
        - Neutral: Mixed or insufficient signals
        """
        primary_drivers = fundamental_attribution.get('primary_drivers', [])
        drag_factors = fundamental_attribution.get('drag_factors', [])
        
        # Count impact balance
        primary_count = len(primary_drivers)
        drag_count = len(drag_factors)
        
        # Calculate total impact
        primary_impact = sum(d.get('impact_score', 0) for d in primary_drivers)
        drag_impact = sum(d.get('impact_score', 0) for d in drag_factors)
        
        net_impact = primary_impact + drag_impact  # drag_impact is negative
        
        # Determine stance
        if primary_count >= 2 and net_impact > 50:
            return 'bullish'
        elif drag_count >= 2 and net_impact < -30:
            return 'bearish'
        else:
            return 'neutral'
    
    def _determine_technical_stance(
        self,
        technical_analysis: Dict[str, Any],
        technical_attribution: Dict[str, Any]
    ) -> str:
        """
        Determine overall technical stance: bullish, neutral, or bearish.
        
        Logic:
        - Bullish: Uptrend regime, bullish momentum, bullish moving averages
        - Bearish: Downtrend regime, bearish momentum, bearish moving averages
        - Neutral: Mixed signals or ranging regime
        """
        primary_drivers = technical_attribution.get('primary_drivers', [])
        drag_factors = technical_attribution.get('drag_factors', [])
        metric_results = technical_analysis.get('metric_results', [])

        # Prefer direct indicator output over inferred naming heuristics.
        bullish_signals, bearish_signals = self._count_technical_directional_signals(metric_results)

        if bullish_signals >= 2 and bullish_signals > bearish_signals:
            return 'bullish'
        if bearish_signals >= 2 and bearish_signals > bullish_signals:
            return 'bearish'

        # Fall back to the technical summary narrative if the indicators are mixed.
        summary = technical_analysis.get('summary', {})
        overall_state = str(summary.get('overall_technical_state', '')).lower()
        if 'bullish technical characteristics' in overall_state or 'uptrend' in overall_state:
            return 'bullish'
        if 'bearish technical characteristics' in overall_state or 'downtrend' in overall_state:
            return 'bearish'

        # Final fallback: use attribution wording when the technical summary is ambiguous.
        for driver in primary_drivers:
            metric_name = driver.get('metric_name', '')
            if 'Uptrend' in metric_name or 'Bullish' in metric_name:
                bullish_signals += 1
            elif 'Downtrend' in metric_name or 'Bearish' in metric_name:
                bearish_signals += 1

        for drag in drag_factors:
            metric_name = drag.get('metric_name', '')
            if 'Uptrend' in metric_name or 'Bullish' in metric_name:
                bearish_signals += 1
            elif 'Downtrend' in metric_name or 'Bearish' in metric_name:
                bullish_signals += 1

        if bullish_signals > bearish_signals + 1:
            return 'bullish'
        if bearish_signals > bullish_signals + 1:
            return 'bearish'
        return 'neutral'
    
    def _evaluate_fundamental_confidence(
        self,
        fundamental_analysis: Dict[str, Any],
        fundamental_attribution: Dict[str, Any]
    ) -> str:
        """
        Evaluate confidence in fundamental stance: high, medium, or low.
        
        Factors:
        - Number of high-confidence metrics
        - Magnitude of primary driver impact scores
        - Data availability
        """
        primary_drivers = fundamental_attribution.get('primary_drivers', [])
        driver_breakdown = fundamental_attribution.get('driver_breakdown', [])
        
        if not driver_breakdown:
            return 'low'
        
        # Count high-confidence metrics
        high_confidence_count = sum(
            1 for d in driver_breakdown
            if d.get('confidence_level') == 'high'
        )
        
        # Calculate average impact of primary drivers
        if primary_drivers:
            avg_primary_impact = sum(
                abs(d.get('impact_score', 0)) for d in primary_drivers
            ) / len(primary_drivers)
        else:
            avg_primary_impact = 0
        
        # Determine confidence
        if high_confidence_count >= 3 and avg_primary_impact > 60:
            return 'high'
        elif high_confidence_count >= 2 or avg_primary_impact > 40:
            return 'medium'
        else:
            return 'low'
    
    def _evaluate_technical_confidence(
        self,
        technical_analysis: Dict[str, Any],
        technical_attribution: Dict[str, Any]
    ) -> str:
        """
        Evaluate confidence in technical stance: high, medium, or low.
        
        Factors:
        - Regime strength
        - Number of confirming indicators
        - Consistency across timeframes
        """
        summary = technical_analysis.get('summary', {})
        metric_results = technical_analysis.get('metric_results', [])
        available_metrics = [
            metric for metric in metric_results
            if metric.get('regime') not in (None, 'unavailable')
        ]

        high_confidence_count = sum(
            1 for metric in available_metrics
            if metric.get('confidence_level') == 'high'
        )

        bullish_signals, bearish_signals = self._count_technical_directional_signals(available_metrics)
        directional_signals = bullish_signals + bearish_signals

        data_availability = summary.get('data_availability', {})
        available_count = data_availability.get('indicators_available', len(available_metrics))
        regime_strength = summary.get('regime_strength', 0.0)

        if available_count >= 3 and high_confidence_count >= 2 and directional_signals >= 2:
            return 'high'
        elif available_count >= 2 and regime_strength > 75.0:
            return 'high'
        elif available_count >= 2 and (high_confidence_count >= 1 or directional_signals >= 1):
            return 'medium'
        elif regime_strength > 50.0 and available_count >= 1:
            return 'medium'
        elif available_metrics:
            return 'medium'
        return 'low'
    
    def _classify_alignment(
        self,
        fundamental_stance: str,
        technical_stance: str,
        fundamental_confidence: str,
        technical_confidence: str
    ) -> str:
        """
        Classify the alignment between fundamental and technical signals.
        
        Classifications:
        - aligned_bullish: Both bullish
        - aligned_bearish: Both bearish
        - fundamental_led: Fundamental stronger, technical weaker/neutral
        - technical_led: Technical stronger, fundamental weaker/neutral
        - conflicted: Opposing stances
        - insufficient_data: Both neutral or low confidence
        """
        # Check for insufficient data
        if (fundamental_stance == 'neutral' and technical_stance == 'neutral'):
            return 'insufficient_data'
        
        # Check for alignment
        if fundamental_stance == technical_stance:
            if fundamental_stance == 'bullish':
                return 'aligned_bullish'
            elif fundamental_stance == 'bearish':
                return 'aligned_bearish'
            else:  # both neutral
                return 'insufficient_data'
        
        # Check for conflicts
        if (fundamental_stance == 'bullish' and technical_stance == 'bearish') or \
           (fundamental_stance == 'bearish' and technical_stance == 'bullish'):
            return 'conflicted'
        
        # Determine which domain leads
        confidence_map = {'high': 3, 'medium': 2, 'low': 1}
        f_conf_score = confidence_map[fundamental_confidence]
        t_conf_score = confidence_map[technical_confidence]
        
        # One is neutral, one has stance
        if fundamental_stance != 'neutral' and technical_stance == 'neutral':
            return 'fundamental_led'
        elif technical_stance != 'neutral' and fundamental_stance == 'neutral':
            return 'technical_led'
        
        # Mixed signals - use confidence to determine leader
        if f_conf_score > t_conf_score:
            return 'fundamental_led'
        else:
            return 'technical_led'
    
    def _identify_dominant_signals(
        self,
        fundamental_attribution: Dict[str, Any],
        technical_attribution: Dict[str, Any],
        fundamental_stance: str,
        technical_stance: str
    ) -> List[Dict[str, Any]]:
        """
        Identify the strongest signals from both domains.
        
        Returns top signals that support the overall stance.
        """
        dominant_signals = []
        
        # Get fundamental primary drivers (top 3)
        f_primary = fundamental_attribution.get('primary_drivers', [])[:3]
        for driver in f_primary:
            dominant_signals.append({
                'domain': 'fundamental',
                'metric_name': driver.get('metric_name'),
                'impact_score': driver.get('impact_score'),
                'reasoning': driver.get('reasoning')
            })
        
        # Get technical primary drivers (top 3)
        t_primary = technical_attribution.get('primary_drivers', [])[:3]
        for driver in t_primary:
            dominant_signals.append({
                'domain': 'technical',
                'metric_name': driver.get('metric_name'),
                'impact_score': driver.get('impact_score'),
                'reasoning': driver.get('reasoning')
            })
        
        # Sort by absolute impact score
        dominant_signals.sort(key=lambda x: abs(x.get('impact_score', 0)), reverse=True)
        
        return dominant_signals[:5]  # Return top 5 overall
    
    def _identify_conflicting_signals(
        self,
        fundamental_attribution: Dict[str, Any],
        technical_attribution: Dict[str, Any],
        fundamental_stance: str,
        technical_stance: str
    ) -> List[Dict[str, Any]]:
        """
        Identify signals that oppose the dominant stance.
        
        Returns drag factors and opposing signals.
        """
        conflicting_signals = []
        
        # Get fundamental drag factors
        f_drag = fundamental_attribution.get('drag_factors', [])
        for drag in f_drag:
            conflicting_signals.append({
                'domain': 'fundamental',
                'metric_name': drag.get('metric_name'),
                'impact_score': drag.get('impact_score'),
                'reasoning': drag.get('reasoning')
            })
        
        # Get technical drag factors
        t_drag = technical_attribution.get('drag_factors', [])
        for drag in t_drag:
            conflicting_signals.append({
                'domain': 'technical',
                'metric_name': drag.get('metric_name'),
                'impact_score': drag.get('impact_score'),
                'reasoning': drag.get('reasoning')
            })
        
        # Sort by impact score (most negative first)
        conflicting_signals.sort(key=lambda x: x.get('impact_score', 0))
        
        return conflicting_signals[:5]  # Return top 5 concerns
    
    def _generate_alignment_summary(
        self,
        fundamental_stance: str,
        technical_stance: str,
        fundamental_confidence: str,
        technical_confidence: str,
        alignment_classification: str,
        dominant_signals: List[Dict[str, Any]],
        conflicting_signals: List[Dict[str, Any]],
        company_name: str
    ) -> str:
        """
        Generate an analyst-style alignment summary paragraph.
        
        Explains:
        - Whether signals agree or conflict
        - Which domain carries more weight and why
        - Where uncertainty remains
        """
        summary_parts = []
        
        # Opening statement based on classification
        if alignment_classification == 'aligned_bullish':
            summary_parts.append(
                f"Both fundamental and technical analysis point in a positive direction for {company_name}. "
                f"The fundamental view is {fundamental_stance} with {fundamental_confidence} confidence, "
                f"while technical indicators show a {technical_stance} stance with {technical_confidence} confidence. "
                "This alignment strengthens the overall bullish case."
            )
        elif alignment_classification == 'aligned_bearish':
            summary_parts.append(
                f"Both fundamental and technical analysis indicate caution for {company_name}. "
                f"The fundamental view is {fundamental_stance} with {fundamental_confidence} confidence, "
                f"aligned with technical indicators showing a {technical_stance} stance at {technical_confidence} confidence. "
                "This dual-domain agreement reinforces the bearish outlook."
            )
        elif alignment_classification == 'fundamental_led':
            summary_parts.append(
                f"The fundamental analysis provides the stronger signal for {company_name}. "
                f"Fundamentals are {fundamental_stance} with {fundamental_confidence} confidence, "
                f"while technical indicators are {technical_stance} with {technical_confidence} confidence. "
                "In this scenario, fundamental metrics carry more weight in the overall assessment."
            )
        elif alignment_classification == 'technical_led':
            summary_parts.append(
                f"Technical indicators provide the clearer signal for {company_name}. "
                f"The technical view is {technical_stance} with {technical_confidence} confidence, "
                f"while fundamentals show a {fundamental_stance} stance with {fundamental_confidence} confidence. "
                "The technical setup takes precedence in this mixed-signal environment."
            )
        elif alignment_classification == 'conflicted':
            summary_parts.append(
                f"Analysis of {company_name} reveals conflicting signals between fundamental and technical domains. "
                f"Fundamentals suggest a {fundamental_stance} outlook ({fundamental_confidence} confidence), "
                f"while technical indicators point to a {technical_stance} stance ({technical_confidence} confidence). "
                "This divergence requires careful interpretation and highlights uncertainty."
            )
        else:  # insufficient_data
            summary_parts.append(
                f"Analysis of {company_name} yields mixed or insufficient signals for a clear directional view. "
                f"Both fundamental ({fundamental_stance}) and technical ({technical_stance}) assessments "
                "indicate neutral positioning or low confidence. More data or clearer trends are needed."
            )
        
        # Add dominant signals context
        if dominant_signals:
            fundamental_count = sum(1 for s in dominant_signals if s['domain'] == 'fundamental')
            technical_count = sum(1 for s in dominant_signals if s['domain'] == 'technical')
            
            if fundamental_count > 0 and technical_count > 0:
                top_signal = dominant_signals[0]
                summary_parts.append(
                    f"The strongest signal comes from {top_signal['domain']} analysis: {top_signal['metric_name']}. "
                )
        
        # Add conflicting signals context if present
        if conflicting_signals:
            summary_parts.append(
                f"However, {len(conflicting_signals)} drag factors warrant attention, "
                f"with {conflicting_signals[0]['metric_name']} being the most significant concern. "
            )
        
        # Closing statement on uncertainty
        if fundamental_confidence == 'low' or technical_confidence == 'low':
            summary_parts.append(
                "Low confidence in one or both domains suggests additional "
                "information may be needed before drawing firm conclusions."
            )
        
        return " ".join(summary_parts)

    def _count_technical_directional_signals(self, metric_results: List[Dict[str, Any]]) -> tuple[int, int]:
        """Count bullish and bearish technical indicators from actual analyzer output."""
        bullish_signals = 0
        bearish_signals = 0

        for metric in metric_results:
            regime = str(metric.get('regime', '')).lower()
            indicator_name = str(metric.get('indicator_name', '')).lower()

            if regime in {'bullish', 'uptrend'}:
                bullish_signals += 1
            elif regime in {'bearish', 'downtrend'}:
                bearish_signals += 1
            elif regime == 'neutral':
                continue
            else:
                if 'uptrend' in indicator_name or 'bullish' in indicator_name:
                    bullish_signals += 1
                elif 'downtrend' in indicator_name or 'bearish' in indicator_name:
                    bearish_signals += 1

        return bullish_signals, bearish_signals


def align_signals(
    fundamental_analysis: Dict[str, Any],
    fundamental_attribution: Dict[str, Any],
    technical_analysis: Dict[str, Any],
    technical_attribution: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Convenience function to perform signal alignment analysis.
    
    Args:
        fundamental_analysis (Dict[str, Any]): Output from FundamentalAnalyzer
        fundamental_attribution (Dict[str, Any]): Output from InsightAttributor (fundamental)
        technical_analysis (Dict[str, Any]): Output from TechnicalAnalyzer
        technical_attribution (Dict[str, Any]): Output from InsightAttributor (technical)
    
    Returns:
        Dict[str, Any]: Signal alignment analysis
    """
    aligner = SignalAligner()
    return aligner.align_signals(
        fundamental_analysis,
        fundamental_attribution,
        technical_analysis,
        technical_attribution
    )


if __name__ == "__main__":
    # Example usage
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    print("SignalAligner Service - Test Mode")
    print("=" * 60)
    print("\nThis service requires analysis and attribution outputs.")
    print("Example integration:")
    print("""
    from app.services.analysis import align_signals
    
    # After running both analysis pipelines
    alignment = align_signals(
        fundamental_analysis,
        fundamental_attribution,
        technical_analysis,
        technical_attribution
    )
    
    # Display alignment
    print(f"Classification: {alignment['alignment_classification']}")
    print(f"Fundamental: {alignment['fundamental_stance']} ({alignment['fundamental_confidence']})")
    print(f"Technical: {alignment['technical_stance']} ({alignment['technical_confidence']})")
    print(f"\\nSummary: {alignment['alignment_summary']}")
    """)
