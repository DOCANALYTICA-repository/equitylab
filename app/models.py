"""
Database models for EquityLab
"""
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import json

db = SQLAlchemy()


class User(db.Model):
    """User accounts"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=True)
    password_hash = db.Column(db.String(255), nullable=False)
    is_guest = db.Column(db.Boolean, default=False)
    dark_mode = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    progress = db.relationship('UserProgress', back_populates='user', uselist=False, cascade='all, delete-orphan')
    quiz_attempts = db.relationship('QuizAttempt', back_populates='user', cascade='all, delete-orphan')
    analyses = db.relationship('AnalysisHistory', back_populates='user', cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check password against hash"""
        return check_password_hash(self.password_hash, password)
    
    def __repr__(self):
        return f'<User {self.username}>'


class UserProgress(db.Model):
    """Track user learning progress"""
    __tablename__ = 'user_progress'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, unique=True)
    
    analyses_run = db.Column(db.Integer, default=0)
    sections_visited = db.Column(db.Text, default='[]')  # JSON array
    quiz_total_attempts = db.Column(db.Integer, default=0)
    quiz_correct_answers = db.Column(db.Integer, default=0)
    
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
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


class QuizAttempt(db.Model):
    """Track individual quiz attempts"""
    __tablename__ = 'quiz_attempts'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    section = db.Column(db.String(50), nullable=False)
    question_key = db.Column(db.String(100), nullable=False)
    selected_answer = db.Column(db.Integer, nullable=False)
    is_correct = db.Column(db.Boolean, nullable=False)
    
    attempted_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    user = db.relationship('User', back_populates='quiz_attempts')
    
    def __repr__(self):
        return f'<QuizAttempt user_id={self.user_id} section={self.section}>'


class AnalysisHistory(db.Model):
    """Track analysis runs"""
    __tablename__ = 'analysis_history'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    ticker = db.Column(db.String(10), nullable=False)
    company_name = db.Column(db.String(200))
    
    run_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    user = db.relationship('User', back_populates='analyses')
    
    def __repr__(self):
        return f'<AnalysisHistory user_id={self.user_id} ticker={self.ticker}>'
