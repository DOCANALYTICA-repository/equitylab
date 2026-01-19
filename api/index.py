"""
Vercel Serverless Handler for EquityLab Flask Application
Exposes the Flask app as a WSGI handler for Vercel's Python runtime.
"""
from app import app

# Vercel expects a WSGI app named 'app' or 'handler'
# The Flask app is already a WSGI application
handler = app
