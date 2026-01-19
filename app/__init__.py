"""
EquityLab - Flask Application Factory
A data-driven web application for explainable stock analysis in Indian markets.
"""
from flask import Flask, render_template, request, jsonify
import logging
from datetime import datetime

# Import analysis services
from app.services.data_fetcher import fetch_stock_data
from app.services.data_normalizer import normalize_stock_data
from app.services.fundamental_analyzer import analyze_fundamentals
from app.services.insight_attributor import attribute_fundamental_insights, attribute_technical_insights
from app.services.technical_analyzer import analyze_technical
from app.services.signal_aligner import align_signals
from app.services.industry_analyzer import analyze_industry
from app.services.industry_company_attributor import classify_industry_company_attribution
from app.services.current_affairs_context import get_current_affairs_context


def create_app():
    """
    Application factory function to create and configure the Flask app.
    
    Returns:
        Flask: Configured Flask application instance
    """
    app = Flask(
        __name__,
        static_folder='static',
        static_url_path='/static',
        template_folder='templates'
    )
    
    # Basic configuration
    app.config['SECRET_KEY'] = 'dev-secret-key-change-in-production'
    app.config['DEBUG'] = True
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    # Homepage route - renders the main analysis form
    @app.route('/')
    def index():
        """
        Render the homepage with stock analysis form.
        """
        return render_template('index.html')
    
    # Analysis route - handles form submission
    @app.route('/run-analysis', methods=['POST'])
    def run_analysis():
        """
        Handle stock analysis form submission.
        Orchestrates the complete analysis pipeline:
        1. Fetch raw stock data
        2. Normalize into snapshot
        3. Run requested analyses
        4. Return structured results
        """
        try:
            # Extract form data
            stock_ticker = request.form.get('stock_ticker', '').strip().upper()
            
            # Validate ticker
            if not stock_ticker:
                return jsonify({
                    'status': 'error',
                    'message': 'Stock ticker is required',
                    'data': None
                }), 400
            
            # Extract selected analysis types
            analysis_types = request.form.getlist('analysis_types')
            
            # Extract metric weights
            metric_weights = {}
            # Map form field names to service parameter names
            weight_mapping = {
                'pe_ratio': 'pe_ratio',
                'roe': 'roe',
                'debt_equity': 'debt_equity',
                'rsi': 'rsi',
                'moving_average': 'moving_average'
            }
            
            for form_key, service_key in weight_mapping.items():
                weight_key = f'weight_{form_key}'
                weight_value = request.form.get(weight_key, '0')
                try:
                    metric_weights[service_key] = float(weight_value)
                except ValueError:
                    metric_weights[service_key] = 0.0
            
            # Also check for revenue_growth if it exists
            revenue_weight = request.form.get('weight_revenue_growth', '0')
            try:
                metric_weights['revenue_growth'] = float(revenue_weight)
            except ValueError:
                metric_weights['revenue_growth'] = 0.0
            
            # Log the request
            logger.info("=" * 60)
            logger.info("Stock Analysis Request")
            logger.info("=" * 60)
            logger.info(f"Ticker: {stock_ticker}")
            logger.info(f"Analysis Types: {analysis_types}")
            logger.info(f"Metric Weights: {metric_weights}")
            
            # Initialize response structure
            analysis_timestamp = datetime.utcnow().isoformat() + 'Z'
            response_data = {
                'status': 'success',
                'ticker': stock_ticker,
                'analysis_timestamp': analysis_timestamp
            }
            
            # Check if any analysis types are selected
            if not analysis_types:
                logger.warning("No analysis types selected")
                response_data['message'] = 'No analysis types selected'
                return jsonify(response_data)
            
            # Determine total steps based on selected analysis types
            total_steps = 2  # Fetch + Normalize (always needed)
            if 'fundamental' in analysis_types:
                total_steps += 2  # Fundamental + Attribution
            if 'technical' in analysis_types:
                total_steps += 2  # Technical + Attribution
            if 'fundamental' in analysis_types and 'technical' in analysis_types:
                total_steps += 1  # Signal Alignment
            
            step_counter = 0
            
            # Step 1: Fetch stock data
            step_counter += 1
            logger.info(f"[{step_counter}/{total_steps}] Fetching stock data for {stock_ticker}...")
            raw_data = fetch_stock_data(stock_ticker)
            
            if not raw_data or raw_data.get('status') == 'error':
                logger.error(f"Failed to fetch data for {stock_ticker}")
                return jsonify({
                    'status': 'error',
                    'message': f'Unable to fetch data for ticker {stock_ticker}. Please verify the ticker symbol.',
                    'data': None
                }), 404
            
            # Step 2: Normalize data into snapshot
            step_counter += 1
            logger.info(f"[{step_counter}/{total_steps}] Normalizing stock data...")
            snapshot = normalize_stock_data(raw_data)
            
            if not snapshot:
                logger.error(f"Failed to normalize data for {stock_ticker}")
                return jsonify({
                    'status': 'error',
                    'message': 'Data normalization failed',
                    'data': None
                }), 500
            
            # Step 2.5: Analyze industry context (always run - provides educational context)
            logger.info(f"Analyzing industry context for {stock_ticker}...")
            industry_context = analyze_industry(stock_ticker, snapshot)
            
            # Add industry context to response
            response_data['industry_context'] = industry_context
            
            # Step 2.6: Get current affairs context (Sprint 4.3)
            logger.info(f"Fetching current affairs context for {stock_ticker}...")
            current_context = get_current_affairs_context(
                stock_ticker,
                industry_context.get('sector', 'Unknown')
            )
            
            # Add current affairs context to response
            response_data['current_affairs_context'] = current_context
            
            # Run fundamental analysis if selected
            if 'fundamental' in analysis_types:
                step_counter += 1
                logger.info(f"[{step_counter}/{total_steps}] Running fundamental analysis...")
                fundamental_results = analyze_fundamentals(snapshot, metric_weights)
                
                if not fundamental_results:
                    logger.error(f"Fundamental analysis failed for {stock_ticker}")
                    return jsonify({
                        'status': 'error',
                        'message': 'Fundamental analysis failed',
                        'data': None
                    }), 500
                
                # Add fundamental analysis to response
                response_data['fundamental_analysis'] = {
                    'metric_results': fundamental_results.get('metric_results', []),
                    'summary': fundamental_results.get('summary', {})
                }
                
                # Generate insight attribution for fundamental analysis
                step_counter += 1
                logger.info(f"[{step_counter}/{total_steps}] Generating insight attribution...")
                attribution = attribute_fundamental_insights(fundamental_results)
                
                # Add attribution to response
                response_data['insight_attribution'] = {
                    'primary_drivers': attribution.get('primary_drivers', []),
                    'secondary_contributors': attribution.get('secondary_contributors', []),
                    'drag_factors': attribution.get('drag_factors', []),
                    'attribution_summary': attribution.get('attribution_summary', '')
                }
                
                # Generate industry vs company attribution (Sprint 4.2)
                logger.info("Classifying signals as industry-aligned vs company-specific...")
                industry_company_attribution = classify_industry_company_attribution(
                    fundamental_results,
                    industry_context,
                    snapshot
                )
                
                # Add industry-company attribution to response
                response_data['industry_company_attribution'] = {
                    'industry_aligned_signals': industry_company_attribution.get('industry_aligned_signals', []),
                    'company_specific_signals': industry_company_attribution.get('company_specific_signals', []),
                    'attribution_summary': industry_company_attribution.get('attribution_summary', '')
                }
            
            # Run technical analysis if selected
            if 'technical' in analysis_types:
                step_counter += 1
                logger.info(f"[{step_counter}/{total_steps}] Running technical analysis...")
                technical_results = analyze_technical(snapshot, metric_weights)
                
                if not technical_results:
                    logger.warning(f"Technical analysis failed for {stock_ticker}")
                    # Don't fail entire request, just skip technical
                    response_data['technical_analysis'] = {
                        'metric_results': [],
                        'summary': {
                            'overall_technical_state': 'Technical analysis unavailable',
                            'key_observations': []
                        }
                    }
                else:
                    # Add technical analysis to response
                    response_data['technical_analysis'] = {
                        'metric_results': technical_results.get('metric_results', []),
                        'summary': technical_results.get('summary', {})
                    }
                    
                    # Generate technical attribution
                    step_counter += 1
                    logger.info(f"[{step_counter}/{total_steps}] Generating technical attribution...")
                    technical_attribution = attribute_technical_insights(technical_results, metric_weights)
                    
                    # Add technical attribution to response
                    response_data['technical_attribution'] = {
                        'company_name': technical_attribution.get('company_name', ''),
                        'primary_drivers': technical_attribution.get('primary_drivers', []),
                        'secondary_contributors': technical_attribution.get('secondary_contributors', []),
                        'drag_factors': technical_attribution.get('drag_factors', []),
                        'attribution_summary': technical_attribution.get('attribution_summary', '')
                    }
            
            # Run signal alignment if both analyses were performed
            if 'fundamental' in analysis_types and 'technical' in analysis_types:
                if fundamental_results and technical_results:
                    step_counter += 1
                    logger.info(f"[{step_counter}/{total_steps}] Aligning signals across domains...")
                    alignment = align_signals(
                        fundamental_results,
                        attribution,
                        technical_results,
                        technical_attribution
                    )
                    
                    # Add signal alignment to response
                    response_data['signal_alignment'] = {
                        'fundamental_stance': alignment.get('fundamental_stance'),
                        'technical_stance': alignment.get('technical_stance'),
                        'fundamental_confidence': alignment.get('fundamental_confidence'),
                        'technical_confidence': alignment.get('technical_confidence'),
                        'alignment_classification': alignment.get('alignment_classification'),
                        'dominant_signals': alignment.get('dominant_signals', []),
                        'conflicting_signals': alignment.get('conflicting_signals', []),
                        'alignment_summary': alignment.get('alignment_summary', '')
                    }
            
            logger.info(f"Analysis completed successfully for {stock_ticker}")
            logger.info("=" * 60)
            
            return jsonify(response_data)
        
        except Exception as e:
            logger.error(f"Error during analysis: {str(e)}", exc_info=True)
            return jsonify({
                'status': 'error',
                'message': f'Analysis error: {str(e)}',
                'data': None
            }), 500
    
    return app


# Create the app instance
app = create_app()
