import logging
from datetime import datetime, timezone
from celery import shared_task

# Import analysis services
from app.services.data import fetch_stock_data, normalize_stock_data
from app.services.analysis import analyze_fundamentals, analyze_technical, align_signals, analyze_industry, classify_industry_company_attribution
from app.services.attribution import attribute_fundamental_insights, attribute_technical_insights, get_current_affairs_context
from app.services.analysis.judgement_analyzer import generate_investment_judgement

logger = logging.getLogger(__name__)
ALLOWED_ANALYSIS_TYPES = {"fundamental", "technical", "industry", "current_affairs"}
GUIDED_METRIC_WEIGHTS = {
    "roe": 40.0,
    "revenue_growth": 30.0,
    "debt_equity": 30.0,
    "pe_ratio": 0.0,
    "rsi": 0.0,
    "moving_average": 0.0,
}


def _normalize_analysis_types(analysis_types):
    """Normalize and validate selected analysis types."""
    if not analysis_types:
        return []

    if isinstance(analysis_types, str):
        raw_values = [analysis_types]
    else:
        raw_values = list(analysis_types)

    normalized = []
    for value in raw_values:
        if value is None:
            continue
        if isinstance(value, str) and "," in value:
            candidates = [part.strip().lower() for part in value.split(",")]
        else:
            candidates = [str(value).strip().lower()]

        for candidate in candidates:
            if candidate and candidate not in normalized:
                normalized.append(candidate)

    return normalized

@shared_task(bind=True)
def run_analysis_task(self, stock_ticker, analysis_types, learning_mode="guided"):
    """
    Background task to run the complete stock analysis pipeline.
    Emits state updates for the frontend to show progress.
    """
    logger.info(f"Starting Celery background analysis for {stock_ticker}")

    normalized_analysis_types = _normalize_analysis_types(analysis_types)
    invalid_types = sorted(set(normalized_analysis_types) - ALLOWED_ANALYSIS_TYPES)
    if invalid_types:
        return {
            "status": "error",
            "message": f"Unsupported analysis type(s): {", ".join(invalid_types)}"
        }
    
    # Initialize response structure
    analysis_timestamp = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    response_data = {
        "status": "success",
        "ticker": stock_ticker,
        "analysis_timestamp": analysis_timestamp,
        "analysis_types": normalized_analysis_types,
        "learning_mode": learning_mode if learning_mode in {"quick", "guided", "deep"} else "guided",
        "warnings": [],
        "analysis_status": "complete"
    }
    
    if not normalized_analysis_types:
        return {"status": "error", "message": "No analysis types selected"}

    # Determine total steps
    total_steps = 2  # Fetch + Normalize
    if "industry" in normalized_analysis_types:
        total_steps += 1
    if "current_affairs" in normalized_analysis_types:
        total_steps += 1
    if "fundamental" in normalized_analysis_types:
        total_steps += 2
    if "technical" in normalized_analysis_types:
        total_steps += 2
    if "fundamental" in normalized_analysis_types and "technical" in normalized_analysis_types:
        total_steps += 1
    
    step_counter = 0

    def emit_progress(msg, step_offset=0):
        nonlocal step_counter
        step_counter += step_offset
        self.update_state(state="PROGRESS", meta={
            "message": msg,
            "current": step_counter,
            "total": total_steps
        })

    def add_warning(message):
        warnings = response_data.setdefault("warnings", [])
        if message not in warnings:
            warnings.append(message)
        response_data["analysis_status"] = "partial"

    try:
        # Step 1: Fetch stock data
        emit_progress(f"Fetching market data for {stock_ticker}...", 1)
        raw_data = fetch_stock_data(stock_ticker)
        
        if not raw_data or raw_data.get("status") == "error":
            return {
                "status": "error",
                "message": f"Unable to fetch data for ticker {stock_ticker}."
            }
        
        # Step 2: Normalize data
        emit_progress(f"Normalizing financial statements...", 1)
        snapshot = normalize_stock_data(raw_data)
        
        if not snapshot:
            return {"status": "error", "message": "Data normalization failed"}
        
        # Step 2.5: Industry Context
        industry_context = None
        if "industry" in normalized_analysis_types:
            emit_progress(f"Analyzing industry sector context...", 1)
            try:
                industry_context = analyze_industry(stock_ticker, snapshot)
                response_data["industry_context"] = industry_context
            except Exception as industry_error:
                    logger.exception("Industry analysis failed")
                    add_warning(f"Industry context unavailable: {industry_error}")
                    response_data["industry_context"] = {
                        "sector": "Unknown",
                        "sub_sector": "Unknown",
                        "industry_snapshot": {},
                        "company_context": {},
                        "inference_prompts": [],
                        "context_status": "unavailable",
                        "source_label": "Analysis unavailable"
                    }
        
        # Step 2.6: Current Affairs
        if "current_affairs" in normalized_analysis_types:
            emit_progress(f"Parsing current affairs...", 1)
            try:
                sector_name = response_data.get("industry_context", {}).get("sector", "Unknown") if "industry" in normalized_analysis_types else "Unknown"
                current_context = get_current_affairs_context(stock_ticker, sector_name)
                response_data["current_affairs_context"] = current_context
            except Exception as context_error:
                logger.exception("Current affairs context failed")
                add_warning(f"Current context unavailable: {context_error}")
                response_data["current_affairs_context"] = {
                    "ticker": stock_ticker,
                    "sector": response_data.get("industry_context", {}).get("sector", "Unknown"),
                    "company_events": [],
                    "sector_events": [],
                    "macro_events": [],
                    "reflection_questions": [],
                    "educational_note": "Current context could not be generated.",
                    "context_status": "unavailable",
                    "source_label": "Analysis unavailable",
                    "freshness_note": "No current context data could be assembled for this run.",
                    "generated_at": analysis_timestamp,
                    "is_simulated": False
                }

        fundamental_results = None
        technical_results = None
        attribution = None
        technical_attribution = None

        if "fundamental" in normalized_analysis_types:
            emit_progress(f"Evaluating fundamental metrics...", 1)
            try:
                fundamental_results = analyze_fundamentals(snapshot)
                if fundamental_results:
                    response_data["fundamental_analysis"] = {
                        "metric_results": fundamental_results.get("metric_results", []),
                        "summary": fundamental_results.get("summary", {})
                    }
                    
                    emit_progress(f"Generating fundamental attributions...", 1)
                    attribution = attribute_fundamental_insights(fundamental_results)
                    response_data["insight_attribution"] = attribution
                    
                    try:
                        industry_company_attribution = classify_industry_company_attribution(
                            fundamental_results, response_data.get("industry_context", {}), snapshot
                        )
                        response_data["industry_company_attribution"] = industry_company_attribution
                    except Exception as attribution_error:
                        logger.exception("Industry/company attribution failed")
                        add_warning(f"Industry-company attribution unavailable: {attribution_error}")
                else:
                    add_warning("Fundamental analysis returned no results.")
                    response_data["fundamental_analysis"] = {
                        "metric_results": [],
                        "summary": {"overall_fundamental_quality": "Fundamental analysis unavailable"}
                    }
            except Exception as fundamental_error:
                logger.exception("Fundamental analysis failed")
                add_warning(f"Fundamental analysis unavailable: {fundamental_error}")
                response_data["fundamental_analysis"] = {
                    "metric_results": [],
                    "summary": {"overall_fundamental_quality": "Fundamental analysis unavailable"}
                }

        if "technical" in normalized_analysis_types:
            emit_progress(f"Evaluating technical momentum...", 1)
            try:
                technical_results = analyze_technical(snapshot)
                if technical_results:
                    response_data["technical_analysis"] = {
                        "metric_results": technical_results.get("metric_results", []),
                        "summary": technical_results.get("summary", {})
                    }
                    
                    emit_progress(f"Generating technical attributions...", 1)
                    try:
                        technical_attribution = attribute_technical_insights(technical_results)
                        response_data["technical_attribution"] = technical_attribution
                    except Exception as tech_attribution_error:
                        logger.exception("Technical attribution failed")
                        add_warning(f"Technical attribution unavailable: {tech_attribution_error}")
                        technical_attribution = None  # Ensure it\"s None on failure
                else:
                    add_warning("Technical analysis returned no results.")
                    response_data["technical_analysis"] = {
                        "metric_results": [],
                        "summary": {"overall_technical_state": "Technical analysis unavailable"}
                    }
            except Exception as technical_error:
                logger.exception("Technical analysis failed")
                add_warning(f"Technical analysis unavailable: {technical_error}")
                response_data["technical_analysis"] = {
                    "metric_results": [],
                    "summary": {"overall_technical_state": "Technical analysis unavailable"}
                }

        if "fundamental" in normalized_analysis_types and "technical" in normalized_analysis_types:
            if fundamental_results and technical_results:
                emit_progress(f"Aligning fundamental & technical signals...", 1)
                alignment = align_signals(
                    fundamental_results, attribution, technical_results, technical_attribution
                )
                response_data["signal_alignment"] = alignment

                # Step: Generate Investment Judgement
                emit_progress(f"Formulating investment judgement...", 1)
                judgement = generate_investment_judgement(fundamental_results, technical_results, alignment)
                response_data["judgement_data"] = judgement
            else:
                add_warning("Signal alignment skipped because one or both core analysis layers were unavailable.")

        # Compute company name
        if snapshot and snapshot.metadata:
            company_name = snapshot.metadata.get("company_name", stock_ticker)
        else:
            company_name = stock_ticker
        response_data["company_name"] = company_name

        if ("fundamental" in normalized_analysis_types or "technical" in normalized_analysis_types) and not fundamental_results and not technical_results:
            return {"status": "error", "message": "Analysis could not be completed."}

        if response_data.get("warnings"):
            response_data["status"] = "success"

        emit_progress(f"Analysis complete!", 0)
        return response_data
        
    except Exception as e:
        logger.exception("Task failed with an error")
        return {"status": "error", "message": str(e)}
