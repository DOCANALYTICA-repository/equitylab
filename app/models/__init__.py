"""
Database models for EquityLab
"""
from app.extensions import db
from .user import User
from .progress import UserProgress
from .quiz import QuizAttempt
from .history import AnalysisHistory

__all__ = ['db', 'User', 'UserProgress', 'QuizAttempt', 'AnalysisHistory']
