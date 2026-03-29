import logging
from datetime import datetime
from celery import shared_task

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

logger = logging.getLogger(__name__)

@shared_task(bind=True)
def run_analysis_task(self, stock_ticker, analysis_types, metric_weights):
    """
    Background task to run the complete stock analysis pipeline.
    Emits state updates for the frontend to show progress.
    """
    logger.info(f"Starting Celery background analysis for {stock_ticker}")
    
    # Initialize response structure
    analysis_timestamp = datetime.utcnow().isoformat() + 'Z'
    response_data = {
        'status': 'success',
        'ticker': stock_ticker,
        'analysis_timestamp': analysis_timestamp
    }
    
    if not analysis_types:
        return {'status': 'error', 'message': 'No analysis types selected'}

    # Determine total steps
    total_steps = 2  # Fetch + Normalize
    if 'fundamental' in analysis_types: total_steps += 2
    if 'technical' in analysis_types: total_steps += 2
    if 'fundamental' in analysis_types and 'technical' in analysis_types: total_steps += 1
    
    step_counter = 0

    def emit_progress(msg, step_offset=0):
        nonlocal step_counter
        step_counter += step_offset
        self.update_state(state='PROGRESS', meta={
            'message': msg,
            'current': step_counter,
            'total': total_steps
        })

    try:
        # Step 1: Fetch stock data
        emit_progress(f"Fetching market data for {stock_ticker}...", 1)
        raw_data = fetch_stock_data(stock_ticker)
        
        if not raw_data or raw_data.get('status') == 'error':
            return {
                'status': 'error',
                'message': f'Unable to fetch data for ticker {stock_ticker}.'
            }
        
        # Step 2: Normalize data
        emit_progress(f"Normalizing financial statements...", 1)
        snapshot = normalize_stock_data(raw_data)
        
        if not snapshot:
            return {'status': 'error', 'message': 'Data normalization failed'}
        
        # Step 2.5: Industry Context
        emit_progress(f"Analyzing industry sector context...", 0)
        industry_context = analyze_industry(stock_ticker, snapshot)
        response_data['industry_context'] = industry_context
        
        # Step 2.6: Current Affairs
        emit_progress(f"Parsing current affairs...", 0)
        current_context = get_current_affairs_context(stock_ticker, industry_context.get('sector', 'Unknown'))
        response_data['current_affairs_context'] = current_context

        fundamental_results = None
        technical_results = None
        attribution = None
        technical_attribution = None

        if 'fundamental' in analysis_types:
            emit_progress(f"Evaluating fundamental metrics...", 1)
            fundamental_results = analyze_fundamentals(snapshot, metric_weights)
            
            if not fundamental_results:
                return {'status': 'error', 'message': 'Fundamental analysis failed'}
            
            response_data['fundamental_analysis'] = {
                'metric_results': fundamental_results.get('metric_results', []),
                'summary': fundamental_results.get('summary', {})
            }
            
            emit_progress(f"Generating fundamental attributions...", 1)
            attribution = attribute_fundamental_insights(fundamental_results)
            response_data['insight_attribution'] = attribution
            
            industry_company_attribution = classify_industry_company_attribution(
                fundamental_results, industry_context, snapshot
            )
            response_data['industry_company_attribution'] = industry_company_attribution

        if 'technical' in analysis_types:
            emit_progress(f"Evaluating technical momentum...", 1)
            technical_results = analyze_technical(snapshot, metric_weights)
            
            if not technical_results:
                response_data['technical_analysis'] = {
                    'metric_results': [],
                    'summary': {'overall_technical_state': 'Technical analysis unavailable'}
                }
            else:
                response_data['technical_analysis'] = {
                    'metric_results': technical_results.get('metric_results', []),
                    'summary': technical_results.get('summary', {})
                }
                
                emit_progress(f"Generating technical attributions...", 1)
                technical_attribution = attribute_technical_insights(technical_results, metric_weights)
                response_data['technical_attribution'] = technical_attribution

        if 'fundamental' in analysis_types and 'technical' in analysis_types:
            if fundamental_results and technical_results:
                emit_progress(f"Aligning fundamental & technical signals...", 1)
                alignment = align_signals(
                    fundamental_results, attribution, technical_results, technical_attribution
                )
                response_data['signal_alignment'] = alignment

        # Compute company name
        company_name = snapshot.metadata.get('company_name', stock_ticker)
        response_data['company_name'] = company_name

        emit_progress(f"Analysis complete!", 0)
        return response_data
        
    except Exception as e:
        logger.exception("Task failed with an error")
        return {'status': 'error', 'message': str(e)}
