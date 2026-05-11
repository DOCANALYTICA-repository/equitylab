"""
Celery tasks for EquityLab
"""
from .analysis_tasks import run_analysis_task

__all__ = ['run_analysis_task']
