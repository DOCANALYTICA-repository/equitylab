"""
Quiz model for EquityLab
"""
from datetime import datetime, timezone
from app.extensions import db


def utc_now():
    return datetime.now(timezone.utc)


class QuizAttempt(db.Model):
    """Track individual quiz attempts"""
    __tablename__ = 'quiz_attempts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    section = db.Column(db.String(50), nullable=False)
    question_key = db.Column(db.String(100), nullable=False)
    selected_answer = db.Column(db.Integer, nullable=False)
    is_correct = db.Column(db.Boolean, nullable=False)
    
    attempted_at = db.Column(db.DateTime, default=utc_now)
    
    # Relationship
    user = db.relationship('User', back_populates='quiz_attempts')
    
    def __repr__(self):
        return f'<QuizAttempt user_id={self.user_id} section={self.section}>'
