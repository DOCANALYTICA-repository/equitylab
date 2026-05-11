"""
User progress model for EquityLab
"""
import json
from datetime import datetime, timezone
from app.extensions import db


def utc_now():
    return datetime.now(timezone.utc)


class UserProgress(db.Model):
    """Track user learning progress"""
    __tablename__ = 'user_progress'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    
    analyses_run = db.Column(db.Integer, default=0)
    sections_visited = db.Column(db.Text, default='[]')  # JSON array
    quiz_total_attempts = db.Column(db.Integer, default=0)
    quiz_correct_answers = db.Column(db.Integer, default=0)
    
    last_updated = db.Column(db.DateTime, default=utc_now, onupdate=utc_now)
    
    # Relationship
    user = db.relationship('User', back_populates='progress')
    
    def get_sections_visited(self):
        """Parse sections_visited JSON"""
        return json.loads(self.sections_visited) if self.sections_visited else []
    
    def add_section_visited(self, section_id):
        """Add section to visited list"""
        sections = self.get_sections_visited()
        if section_id not in sections:
            sections.append(section_id)
            self.sections_visited = json.dumps(sections)
    
    def get_quiz_accuracy(self):
        """Calculate quiz accuracy percentage"""
        if self.quiz_total_attempts == 0:
            return 0
        return round((self.quiz_correct_answers / self.quiz_total_attempts) * 100, 1)
    
    def __repr__(self):
        return f'<UserProgress user_id={self.user_id}>'
