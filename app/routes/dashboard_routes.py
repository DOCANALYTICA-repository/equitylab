"""
Dashboard routes for EquityLab
"""
from flask import Blueprint, render_template, session, abort
from datetime import datetime, timedelta, timezone
import json

from app.auth import login_required
from app.models import User, UserProgress, AnalysisHistory, QuizAttempt
from app.extensions import db


dashboard_bp = Blueprint('dashboard', __name__)


def register_dashboard_routes(app):
    """Register dashboard routes with the Flask app"""
    app.register_blueprint(dashboard_bp)


def _snapshot_dict(history):
        """Safely parse stored analysis snapshot."""
        if not history or not getattr(history, 'analysis_snapshot', None):
            return {}
        try:
            if isinstance(history.analysis_snapshot, dict):
                return history.analysis_snapshot
            return json.loads(history.analysis_snapshot)
        except Exception:
            return {}


def _compare_snapshots(current_snapshot, previous_snapshot):
        """Build a compact compare summary between two analysis runs."""
        if not current_snapshot:
            return []

        changes = []

        current_learning = current_snapshot.get('learning_mode')
        previous_learning = previous_snapshot.get('learning_mode') if previous_snapshot else None
        if current_learning and current_learning != previous_learning:
            changes.append(f"Learning mode changed from {previous_learning or 'unknown'} to {current_learning}.")

        current_status = current_snapshot.get('analysis_status')
        previous_status = previous_snapshot.get('analysis_status') if previous_snapshot else None
        if current_status and current_status != previous_status:
            changes.append(f"Result completeness changed from {previous_status or 'unknown'} to {current_status}.")

        current_alignment = current_snapshot.get('alignment_classification')
        previous_alignment = previous_snapshot.get('alignment_classification') if previous_snapshot else None
        if current_alignment and current_alignment != previous_alignment:
            changes.append(f"Signal alignment shifted from {previous_alignment or 'unknown'} to {current_alignment}.")

        current_fundamental = current_snapshot.get('fundamental_overview')
        previous_fundamental = previous_snapshot.get('fundamental_overview') if previous_snapshot else None
        if current_fundamental and current_fundamental != previous_fundamental:
            changes.append("The fundamental summary changed since the previous run.")

        current_technical = current_snapshot.get('technical_overview')
        previous_technical = previous_snapshot.get('technical_overview') if previous_snapshot else None
        if current_technical and current_technical != previous_technical:
            changes.append("The technical summary changed since the previous run.")

        current_warnings = set(current_snapshot.get('warnings', []))
        previous_warnings = set(previous_snapshot.get('warnings', [])) if previous_snapshot else set()
        if current_warnings != previous_warnings:
            changes.append("The trust notes/warnings changed between runs.")

        if not changes:
            changes.append("The overall picture looks broadly similar to the previous run.")

        return changes


def _build_revisit_cards(analyses):
        """Create compare/revisit cards from recent analysis history."""
        compare_cards = []
        by_ticker = {}

        for analysis in analyses:
            by_ticker.setdefault(analysis.ticker, []).append(analysis)

        for ticker, entries in by_ticker.items():
            if len(entries) < 2:
                continue

            latest = entries[0]
            previous = entries[1]
            latest_snapshot = _snapshot_dict(latest)
            previous_snapshot = _snapshot_dict(previous)
            changes = _compare_snapshots(latest_snapshot, previous_snapshot)

            compare_cards.append({
                'ticker': ticker,
                'latest_id': latest.id,
                'latest_run_at': latest.run_at,
                'latest_mode': latest.learning_mode or latest_snapshot.get('learning_mode', 'guided'),
                'latest_status': latest.analysis_status or latest_snapshot.get('analysis_status', 'complete'),
                'comparison_summary': changes,
                'latest_alignment': latest_snapshot.get('alignment_classification'),
                'previous_alignment': previous_snapshot.get('alignment_classification'),
                'latest_fundamental': latest_snapshot.get('fundamental_overview'),
                'latest_technical': latest_snapshot.get('technical_overview')
            })

        return compare_cards


@dashboard_bp.route('/dashboard')
@login_required
def dashboard():
        """User dashboard - requires authentication"""
        user = db.session.get(User, session['user_id'])
        if not user:
            session.clear()
            return render_template('pages/login.html')
        
        # Get user statistics
        progress = UserProgress.query.filter_by(user_id=user.id).first()
        if not progress:
            progress = UserProgress(user_id=user.id)
            db.session.add(progress)
            db.session.commit()
        
        # Get recent analyses
        recent_analyses = AnalysisHistory.query.filter_by(user_id=user.id)\
            .order_by(AnalysisHistory.run_at.desc())\
            .limit(10)\
            .all()
        revisit_cards = _build_revisit_cards(recent_analyses)
        
        # Calculate 30-day streak data
        thirty_days_ago = datetime.now(timezone.utc) - timedelta(days=30)
        activity_records = AnalysisHistory.query.filter(
            AnalysisHistory.user_id == user.id,
            AnalysisHistory.run_at >= thirty_days_ago
        ).all()
        
        # Build activity map (YYYY-MM-DD -> count)
        activity_map = {}
        for record in activity_records:
            day_str = record.run_at.strftime('%Y-%m-%d')
            activity_map[day_str] = activity_map.get(day_str, 0) + 1
            
        # Generate list of last 30 dates for the grid
        last_30_days = []
        for i in range(29, -1, -1):
            d = datetime.now(timezone.utc) - timedelta(days=i)
            last_30_days.append(d.strftime('%Y-%m-%d'))
            
        # Get quiz statistics
        total_quizzes = QuizAttempt.query.filter_by(user_id=user.id).count()
        correct_quizzes = QuizAttempt.query.filter_by(user_id=user.id, is_correct=True).count()
        
        stats = {
            'analyses_run': progress.analyses_run,
            'sections_visited': progress.get_sections_visited(),
            'sections_mastered': len(progress.get_sections_visited()),
            'quiz_attempts': progress.quiz_total_attempts,
            'quiz_accuracy': progress.get_quiz_accuracy(),
            'recent_analyses': recent_analyses,
            'revisit_cards': revisit_cards,
            'activity_map': activity_map,
            'last_30_days': last_30_days
        }
        
        return render_template('pages/dashboard.html', user=user, stats=stats)


@dashboard_bp.route('/dashboard/revisit/<int:analysis_id>')
@login_required
def revisit_analysis(analysis_id):
        """Open a revisit view for a previous analysis run."""
        user = db.session.get(User, session['user_id'])
        if not user:
            session.clear()
            return render_template('pages/login.html')
        analysis = AnalysisHistory.query.filter_by(id=analysis_id, user_id=user.id).first()
        if not analysis:
            abort(404)

        recent_history = AnalysisHistory.query.filter_by(user_id=user.id, ticker=analysis.ticker)\
            .order_by(AnalysisHistory.run_at.desc()).all()

        current_snapshot = _snapshot_dict(analysis)
        previous_snapshot = _snapshot_dict(recent_history[1]) if len(recent_history) > 1 else {}
        comparison_summary = _compare_snapshots(current_snapshot, previous_snapshot)

        return render_template(
            'pages/analysis_compare.html',
            user=user,
            analysis=analysis,
            current_snapshot=current_snapshot,
            previous_snapshot=previous_snapshot,
            comparison_summary=comparison_summary
        )
