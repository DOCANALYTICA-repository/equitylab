"""
Analysis routes for EquityLab
"""
from flask import Blueprint, current_app, render_template, request, jsonify, session
import logging
import sys
import os
import json
from datetime import datetime

from app.services.data import fetch_stock_data, normalize_stock_data
from app.services.analysis import analyze_fundamentals, analyze_technical, align_signals, analyze_industry, classify_industry_company_attribution
from app.services.attribution import attribute_fundamental_insights, attribute_technical_insights, get_current_affairs_context
from app.auth import login_required
from app.models import User, UserProgress, AnalysisHistory
from app.extensions import db


analysis_bp = Blueprint('analysis', __name__)
logger = logging.getLogger(__name__)
ALLOWED_ANALYSIS_TYPES = {'fundamental', 'technical', 'industry', 'current_affairs'}


def register_analysis_routes(app):
    """Register analysis routes with the Flask app"""
    app.register_blueprint(analysis_bp)


@analysis_bp.route('/')
def landing():
        """Render the landing page explaining EquityLab."""
        if 'user_id' in session:
            from flask import redirect, url_for
            return redirect(url_for('dashboard.dashboard'))
        return render_template('pages/landing.html')


@analysis_bp.route('/app')
@login_required
def index():
        """Render the analysis application interface."""
        user = db.session.get(User, session['user_id'])
        user_stats = {
            'analyses_run': 0,
            'sections_visited': [],
            'quiz_attempts': 0,
            'quiz_accuracy': 0
        }
        
        if user:
            progress = UserProgress.query.filter_by(user_id=user.id).first()
            if progress:
                user_stats = {
                    'analyses_run': progress.analyses_run,
                    'sections_visited': progress.get_sections_visited(),
                    'quiz_attempts': progress.quiz_total_attempts,
                    'quiz_accuracy': progress.get_quiz_accuracy()
                }
        
        return render_template('pages/index.html', user=user, user_stats=user_stats)
    
def clean_json_types(obj):
        """Recursively convert numpy types & NaNs to standard JSON-serializable Python types."""
        if isinstance(obj, dict):
            return {str(k): clean_json_types(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [clean_json_types(i) for i in obj]
        elif hasattr(obj, 'item') and callable(getattr(obj, 'item')):
            # Numpy numeric types have an `.item()` method that returns standard Python scalar
            try:
                val = obj.item()
                import math
                if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
                    return None
                return val
            except Exception:
                return str(obj)
        else:
            import math
            import pandas as pd
            if isinstance(obj, pd.Timestamp):
                return obj.isoformat()
            if isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
                return None
        return obj


def _normalize_analysis_types(raw_analysis_types):
        """Normalize, deduplicate, and validate analysis selections."""
        if raw_analysis_types is None:
            return []

        if isinstance(raw_analysis_types, str):
            raw_values = [raw_analysis_types]
        else:
            raw_values = list(raw_analysis_types)

        normalized = []
        for value in raw_values:
            if value is None:
                continue
            if isinstance(value, str) and ',' in value:
                candidates = [part.strip().lower() for part in value.split(',')]
            else:
                candidates = [str(value).strip().lower()]

            for candidate in candidates:
                if candidate and candidate not in normalized:
                    normalized.append(candidate)

        return normalized


def _build_analysis_snapshot(result):
        """Build a compact analysis snapshot for history and comparison views."""
        if not isinstance(result, dict):
            return {}

        snapshot = {
            'ticker': result.get('ticker'),
            'company_name': result.get('company_name'),
            'analysis_timestamp': result.get('analysis_timestamp'),
            'analysis_types': result.get('analysis_types', []),
            'learning_mode': result.get('learning_mode', 'guided'),
            'analysis_status': result.get('analysis_status', result.get('status', 'complete')),
            'warnings': result.get('warnings', []),
            'industry_sector': result.get('industry_context', {}).get('sector'),
            'context_status': result.get('current_affairs_context', {}).get('context_status'),
            'fundamental_overview': result.get('fundamental_analysis', {}).get('summary', {}).get('overall_fundamental_quality'),
            'technical_overview': result.get('technical_analysis', {}).get('summary', {}).get('overall_technical_state'),
            'alignment_classification': result.get('signal_alignment', {}).get('alignment_classification'),
            'dominant_signals': [
                signal.get('metric_name')
                for signal in result.get('signal_alignment', {}).get('dominant_signals', [])[:3]
                if signal.get('metric_name')
            ],
            'conflicting_signals': [
                signal.get('metric_name')
                for signal in result.get('signal_alignment', {}).get('conflicting_signals', [])[:3]
                if signal.get('metric_name')
            ]
        }

        # Extract numeric metrics for side-by-side Time-Machine drift calculation
        metrics = {}
        fundamentals = result.get('fundamental_analysis', {}) or {}
        if isinstance(fundamentals, dict):
            for metric in fundamentals.get('metric_results', []):
                if not isinstance(metric, dict):
                    continue
                m_id = metric.get('metric_id')
                val = metric.get('computed_value')
                if m_id in ['roe', 'revenue_growth', 'debt_to_equity'] and val is not None:
                    try:
                        metrics[m_id] = float(val)
                    except (TypeError, ValueError):
                        pass

        technicals = result.get('technical_analysis', {}) or {}
        if isinstance(technicals, dict):
            for metric in technicals.get('metric_results', []):
                if not isinstance(metric, dict):
                    continue
                m_id = metric.get('metric_id')
                val = metric.get('computed_value')
                if m_id in ['rsi', 'sma_50', 'sma_200', 'current_price'] and val is not None:
                    try:
                        metrics[m_id] = float(val)
                    except (TypeError, ValueError):
                        pass

        snapshot['metrics'] = metrics
        return snapshot


def _record_analysis_history(result):
        """Persist a completed analysis so dashboard/revisit views can compare it later."""
        if 'user_id' not in session or not isinstance(result, dict):
            return

        user = db.session.get(User, session['user_id'])
        if not user:
            return

        try:
            progress = UserProgress.query.filter_by(user_id=user.id).first()
            if not progress:
                progress = UserProgress()
                progress.user_id = user.id
                db.session.add(progress)

            history = AnalysisHistory()
            history.user_id = user.id
            history.ticker = result.get('ticker', '')
            history.company_name = result.get('company_name', '')
            history.learning_mode = result.get('learning_mode', 'guided')
            history.analysis_status = result.get('analysis_status', result.get('status', 'complete'))
            history.set_snapshot(_build_analysis_snapshot(result))

            progress.analyses_run += 1
            db.session.add(history)
            db.session.commit()
        except Exception as exc:
            db.session.rollback()
            logger.error(f"Error tracking analysis history: {exc}")


def _compare_snapshots(current_snapshot, previous_snapshot):
    """Compare two analysis snapshots and summarize what changed, including structured deltas."""
    if not isinstance(current_snapshot, dict) or not current_snapshot:
        return []

    changes = []
    previous_snapshot = previous_snapshot if isinstance(previous_snapshot, dict) else {}

    # Basic text differences
    fields = [
        ('learning_mode', 'Learning mode'),
        ('analysis_status', 'Result completeness'),
        ('alignment_classification', 'Signal alignment'),
        ('fundamental_overview', 'Fundamental summary'),
        ('technical_overview', 'Technical summary')
    ]

    for field, label in fields:
        current_value = current_snapshot.get(field)
        previous_value = previous_snapshot.get(field)
        if current_value and current_value != previous_value:
            if previous_value:
                changes.append(f"{label} changed from {previous_value} to {current_value}.")
            else:
                changes.append(f"{label} is now {current_value}.")

    # Numeric comparisons for Time-Machine
    curr_metrics = current_snapshot.get('metrics', {}) or {}
    prev_metrics = previous_snapshot.get('metrics', {}) or {}

    metric_labels = {
        'roe': ('Return on Equity (ROE)', '%'),
        'revenue_growth': ('Revenue Growth', '%'),
        'debt_to_equity': ('Debt to Equity', ''),
        'rsi': ('RSI', ''),
        'current_price': ('Current Price', '₹')
    }

    for key, (label, unit) in metric_labels.items():
        if key in curr_metrics and key in prev_metrics:
            c_val = curr_metrics[key]
            p_val = prev_metrics[key]
            if c_val != p_val:
                diff = c_val - p_val
                arrow = '▲' if diff > 0 else '▼'
                diff_str = f"{arrow} {abs(diff):.2f}"
                
                if unit == '%':
                    changes.append(f"{label} changed from {p_val:.2f}% to {c_val:.2f}% ({diff_str}%)")
                elif unit == '₹':
                    changes.append(f"{label} changed from ₹{p_val:.2f} to ₹{c_val:.2f} ({diff_str})")
                else:
                    changes.append(f"{label} changed from {p_val:.2f} to {c_val:.2f} ({diff_str})")

    current_warnings = set(current_snapshot.get('warnings', []))
    previous_warnings = set(previous_snapshot.get('warnings', []))
    if current_warnings != previous_warnings:
        if current_warnings and not previous_warnings:
            changes.append('New warnings or trust notes appeared in this run.')
        elif previous_warnings and not current_warnings:
            changes.append('Warnings cleared compared with the previous run.')
        else:
            changes.append('Warnings changed between runs.')

    if not changes:
        changes.append('The overall picture looks broadly similar to the previous run.')

    return changes


def _attach_revisit_context(result):
        """Add compare/revisit context to a fresh analysis result."""
        if 'user_id' not in session or not isinstance(result, dict):
            return result

        user = db.session.get(User, session['user_id'])
        if not user:
            return result

        current_snapshot = _build_analysis_snapshot(result)
        ticker = current_snapshot.get('ticker')
        if not ticker:
            return result

        previous_history = AnalysisHistory.query.filter_by(user_id=user.id, ticker=ticker)\
            .order_by(AnalysisHistory.run_at.desc()).first()

        if previous_history:
            previous_snapshot = previous_history.get_snapshot() or {}
            result['comparison_summary'] = _compare_snapshots(current_snapshot, previous_snapshot)
            result['previous_analysis_timestamp'] = previous_snapshot.get('analysis_timestamp')
            result['previous_analysis_id'] = previous_history.id

        return result


@analysis_bp.route('/run-analysis', methods=['POST'])
@login_required
def run_analysis():
        """Handle stock analysis form submission."""
        stock_ticker = ''
        analysis_types = []
        learning_mode = 'guided'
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
            analysis_types = _normalize_analysis_types(request.form.getlist('analysis_types'))

            if not analysis_types:
                return jsonify({
                    'status': 'error',
                    'message': 'Select at least one analysis type.',
                    'data': None
                }), 400

            invalid_types = sorted(set(analysis_types) - ALLOWED_ANALYSIS_TYPES)
            if invalid_types:
                return jsonify({
                    'status': 'error',
                    'message': f"Unsupported analysis type(s): {', '.join(invalid_types)}",
                    'data': None
                }), 400

            learning_mode = request.form.get('learning_mode', 'guided').strip().lower()
            if learning_mode not in {'quick', 'guided', 'deep'}:
                learning_mode = 'guided'
            
            # Detect serverless environment
            is_serverless = any([
                os.environ.get('VERCEL') == '1',
                os.environ.get('VERCEL_ENV'),
                os.environ.get('VERCEL_URL'),
                os.environ.get('AWS_EXECUTION_ENV')
            ])
            
            if os.environ.get('CI') or os.environ.get('PYTEST_CURRENT_TEST'):
                is_serverless = False
            
            if 'pytest' in sys.modules:
                is_serverless = False
            
            # If running in a serverless/CI environment with Celery disabled, run synchronously
            disable_celery = current_app.config.get('DISABLE_CELERY', False) or is_serverless
            if disable_celery:
                logger.info("Running synchronous analysis (no Celery) due to environment")
                from app.tasks import run_analysis_task
                task_result = run_analysis_task.apply(
                    args=[stock_ticker, analysis_types, learning_mode]
                )
                result = task_result.get()
                cleaned_result = clean_json_types(result)
                cleaned_result = _attach_revisit_context(cleaned_result)
                if cleaned_result.get('status') == 'success':
                    _record_analysis_history(cleaned_result)
                return jsonify(cleaned_result)

            # Log the request
            logger.info("=" * 60)
            logger.info("Stock Analysis Request")
            logger.info("=" * 60)
            logger.info(f"Ticker: {stock_ticker}")
            logger.info(f"Analysis Types: {analysis_types}")
            logger.info(f"Learning Mode: {learning_mode}")
            
            # Dispatch to Celery background task
            from app.tasks import run_analysis_task
            task = run_analysis_task.delay(stock_ticker, analysis_types, learning_mode)

            # Track analysis for authenticated users
            if 'user_id' in session:
                logger.debug("Analysis will be tracked when a result is available")

            logger.info(f"Dispatched Celery task {task.id} for {stock_ticker}")

            if task.ready():
                result = task.get()
                cleaned_result = clean_json_types(result)
                cleaned_result = _attach_revisit_context(cleaned_result)
                if cleaned_result.get('status') == 'success':
                    _record_analysis_history(cleaned_result)
                return jsonify(cleaned_result)

            return jsonify({
                'status': 'accepted',
                'task_id': task.id,
                'ticker': stock_ticker
            }), 202
        except Exception as e:
            # Fallback: try to run the analysis synchronously via Celery's apply()
            logger.error(f"Error dispatching analysis task: {e}. Trying synchronous fallback.")
            try:
                from app.tasks import run_analysis_task
                task_result = run_analysis_task.apply(
                    args=[stock_ticker, analysis_types, learning_mode]
                )
                result = task_result.get()
                cleaned_result = clean_json_types(result)
                cleaned_result = _attach_revisit_context(cleaned_result)
                if cleaned_result.get('status') == 'success':
                    _record_analysis_history(cleaned_result)
                return jsonify(cleaned_result)
            except Exception as e2:
                logger.error(f"Synchronous fallback failed: {e2}")
                return jsonify({
                    'status': 'error',
                    'message': 'Analysis could not be executed at this time. Please try again later.'
                }), 500


@analysis_bp.route('/api/task-status/<task_id>', methods=['GET'])
def task_status(task_id):
        """Poll the status of a Celery background task."""
        from app.extensions import celery
        task = celery.AsyncResult(task_id)
        
        if task.state == 'PENDING':
            response = {
                'state': task.state,
                'message': 'Queued for processing...',
                'current': 0, 'total': 1
            }
        elif task.state != 'FAILURE':
            # SUCCESS or PROGRESS state
            response = {
                'state': task.state,
                'message': task.info.get('message', '') if isinstance(task.info, dict) else '',
                'current': task.info.get('current', 0) if isinstance(task.info, dict) else 0,
                'total': task.info.get('total', 1) if isinstance(task.info, dict) else 1
            }
            if task.state == 'SUCCESS':
                response['result'] = task.info
        else:
            response = {
                'state': task.state,
                'message': str(task.info)
            }
        
        # Clean numpy types for safe serialization
        cleaned_response = clean_json_types(response)
        return jsonify(cleaned_response)


@analysis_bp.route('/api/user-stats', methods=['GET'])
def user_stats():
        """Get current user's progress statistics."""
        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
            if user:
                progress = UserProgress.query.filter_by(user_id=user.id).first()
                if progress:
                    stats = {
                        'analyses_run': progress.analyses_run,
                        'sections_visited': progress.get_sections_visited(),
                        'quiz_attempts': progress.quiz_total_attempts,
                        'quiz_accuracy': progress.get_quiz_accuracy()
                    }
                    return jsonify({
                        'user_id': user.username,
                        'stats': stats
                    })
        
        return jsonify({
            'user_id': 'guest',
            'stats': {
                'analyses_run': 0,
                'sections_visited': [],
                'quiz_attempts': 0,
                'quiz_accuracy': 0
            }
        })


@analysis_bp.route('/api/track-section', methods=['POST'])
def track_section():
        """Track when a user visits a section."""
        data = request.get_json(silent=True) or {}
        section = data.get('section')
        if not section or not isinstance(section, str):
            return jsonify({'status': 'error', 'message': 'Section name must be a non-empty string'}), 400
        section = section.strip()
        if len(section) > 50:
            return jsonify({'status': 'error', 'message': 'Section name is too long'}), 400

        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
            if user:
                progress = UserProgress.query.filter_by(user_id=user.id).first()
                if not progress:
                    progress = UserProgress(user_id=user.id)
                    db.session.add(progress)
                progress.add_section_visited(section)
                db.session.commit()
            return jsonify({'status': 'success'})
        return jsonify({'status': 'success', 'guest': True})


@analysis_bp.route('/api/submit-quiz', methods=['POST'])
def submit_quiz():
        """Record quiz attempt and return feedback."""
        data = request.get_json(silent=True) or {}
        section = data.get('section')
        question_id = data.get('question_id')
        
        if not section or not isinstance(section, str) or not question_id or not isinstance(question_id, str):
            return jsonify({'success': False, 'error': 'Section and question_id must be non-empty strings'}), 400

        section = section.strip()
        question_id = question_id.strip()

        if len(section) > 50 or len(question_id) > 100:
            return jsonify({'success': False, 'error': 'Input fields exceed length limits'}), 400

        try:
            selected_answer = int(data.get('answer'))
            correct_answer = int(data.get('correct'))
        except (TypeError, ValueError):
            return jsonify({'success': False, 'error': 'Answers must be numeric.'}), 400

        if selected_answer < 0 or correct_answer < 0 or selected_answer > 10 or correct_answer > 10:
            return jsonify({'success': False, 'error': 'Answers out of bounds.'}), 400
        
        is_correct = (selected_answer == correct_answer)
        
        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
            if user:
                progress = UserProgress.query.filter_by(user_id=user.id).first()
                if not progress:
                    progress = UserProgress(user_id=user.id)
                    db.session.add(progress)
                
                progress.quiz_total_attempts += 1
                if is_correct:
                    progress.quiz_correct_answers += 1
                
                # Store individual attempt
                from app.models.quiz import QuizAttempt
                attempt = QuizAttempt()
                attempt.user_id = user.id
                attempt.section = section
                attempt.question_key = question_id
                attempt.selected_answer = selected_answer
                attempt.is_correct = is_correct
                db.session.add(attempt)
                db.session.commit()
                
                return jsonify({
                    'is_correct': is_correct,
                    'total_attempts': progress.quiz_total_attempts,
                    'accuracy': progress.get_quiz_accuracy()
                })
        
        # Guest user - no persistence
        return jsonify({
            'is_correct': is_correct,
            'total_attempts': 0,
            'accuracy': 0
        })


@analysis_bp.route('/api/update-theme', methods=['POST'])
def update_theme():
        """Update user's theme preference."""
        if 'user_id' not in session:
            return jsonify({'success': False, 'message': 'Not authenticated'}), 401
        
        data = request.get_json(silent=True) or {}
        theme = data.get('theme')
        
        if theme not in ['light', 'dark']:
            return jsonify({'success': False, 'message': 'Invalid theme'}), 400
        
        user = db.session.get(User, session['user_id'])
        user.dark_mode = (theme == 'dark')
        db.session.commit()
        
        return jsonify({'success': True, 'theme': theme})

@analysis_bp.route('/current-affairs/<ticker>')
@login_required
def current_affairs(ticker):
    """Render the current affairs analysis page."""
    user = db.session.get(User, session['user_id'])
    context = get_current_affairs_context(ticker)
    return render_template('pages/current_affairs.html', user=user, ticker=ticker, context=context)
