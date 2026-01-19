"""
Vercel Serverless Handler for EquityLab Flask Application
Exposes the Flask app for Vercel's Python runtime.
"""
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app

# Vercel expects the Flask app to be named 'app'
# Do not rename or wrap it
