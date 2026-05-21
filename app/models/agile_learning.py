"""
Agile learning database models for EquityLab
"""
from datetime import datetime, timezone
from app.extensions import db

def utc_now():
    return datetime.now(timezone.utc)

class LearningSprint(db.Model):
    """User sprints with structured parameters"""
    __tablename__ = 'learning_sprints'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id', ondelete='CASCADE'), nullable=False)
    
    sprint_goal = db.Column(db.String(200), nullable=False)
    duration_days = db.Column(db.Integer, default=3)  # 1, 3, 5, 7, 14 days
    started_at = db.Column(db.DateTime, default=utc_now)
    ends_at = db.Column(db.DateTime, nullable=False)
    
    target_velocity = db.Column(db.Integer, default=30)
    achieved_velocity = db.Column(db.Integer, default=0)
    is_completed = db.Column(db.Boolean, default=False)

    # Relationships
    user = db.relationship('User', backref=db.backref('sprints', cascade='all, delete-orphan'))
    backlog_items = db.relationship('SprintBacklogItem', backref='sprint', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<LearningSprint {self.id} goal="{self.sprint_goal}" completed={self.is_completed}>'

class SprintBacklogItem(db.Model):
    """Backlog mapping table for Kanban card movement"""
    __tablename__ = 'sprint_backlog_items'
    
    id = db.Column(db.Integer, primary_key=True)
    sprint_id = db.Column(db.Integer, db.ForeignKey('learning_sprints.id', ondelete='CASCADE'), nullable=False)
    module_id = db.Column(db.String(50), db.ForeignKey('micro_modules.id', ondelete='CASCADE'), nullable=False)
    status = db.Column(db.String(20), default='to_do')  # 'to_do', 'in_progress', 'done'

    # Relationships
    module = db.relationship('MicroModule')

    def __repr__(self):
        return f'<SprintBacklogItem sprint_id={self.sprint_id} module={self.module_id} status={self.status}>'
