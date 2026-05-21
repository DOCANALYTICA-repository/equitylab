"""
Micro-learning database models for EquityLab
"""
from datetime import datetime, timezone
from app.extensions import db

def utc_now():
    return datetime.now(timezone.utc)

class MicroModule(db.Model):
    """Bite-sized conceptual module with explicit difficulty difficulty points"""
    __tablename__ = 'micro_modules'
    
    id = db.Column(db.String(50), primary_key=True)  # e.g. 'fund_roe', 'tech_rsi'
    category = db.Column(db.String(30), index=True, nullable=False)  # 'fundamental', 'technical', 'industry'
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    difficulty_points = db.Column(db.Integer, default=10)  # 10 (Beg), 20 (Int), 30 (Adv)

    def __repr__(self):
        return f'<MicroModule {self.id} difficulty={self.difficulty_points}>'

class UserMicroProgress(db.Model):
    """Tracks which user has completed which micro-learning module"""
    __tablename__ = 'user_micro_progress'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    module_id = db.Column(db.String(50), db.ForeignKey('micro_modules.id', ondelete='CASCADE'), nullable=False)
    completed_at = db.Column(db.DateTime, default=utc_now)

    # Relationships
    user = db.relationship('User', backref=db.backref('micro_progress', cascade='all, delete-orphan'))
    module = db.relationship('MicroModule')

    def __repr__(self):
        return f'<UserMicroProgress user_id={self.user_id} module_id={self.module_id}>'
