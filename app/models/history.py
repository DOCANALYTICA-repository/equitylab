"""
Analysis history model for EquityLab
"""
from datetime import datetime, timezone
import json
from app.extensions import db


def utc_now():
    return datetime.now(timezone.utc)


class AnalysisHistory(db.Model):
    """Track analysis runs"""
    __tablename__ = 'analysis_history'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    ticker = db.Column(db.String(10), nullable=False)
    company_name = db.Column(db.String(200))
    learning_mode = db.Column(db.String(20), default='guided')
    analysis_status = db.Column(db.String(20), default='complete')
    analysis_snapshot = db.Column(db.Text)
    
    run_at = db.Column(db.DateTime, default=utc_now)
    
    # Relationship
    user = db.relationship('User', back_populates='analyses')
    
    def __repr__(self):
        return f'<AnalysisHistory user_id={self.user_id} ticker={self.ticker}>'

    def set_snapshot(self, payload):
        """Store a compact JSON snapshot of the analysis result."""
        if payload is None:
            self.analysis_snapshot = None
            return

        if isinstance(payload, str):
            self.analysis_snapshot = payload
            return

        self.analysis_snapshot = json.dumps(payload, ensure_ascii=False)

    def get_snapshot(self):
        """Return the stored analysis snapshot as a dict."""
        if not self.analysis_snapshot:
            return {}
        if isinstance(self.analysis_snapshot, dict):
            return self.analysis_snapshot or {}
        try:
            payload = json.loads(self.analysis_snapshot)
            return payload if isinstance(payload, dict) else {}
        except Exception:
            return {}
