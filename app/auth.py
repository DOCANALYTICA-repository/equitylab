"""
Authentication utilities and decorators
"""
from functools import wraps
from flask import session, redirect, url_for, flash
from app.models import User
from app.extensions import db


def login_required(f):
    """
    Decorator for routes that require authentication.
    Redirects to login page if user is not authenticated.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


def guest_allowed(f):
    """
    Decorator for routes that allow both authenticated and guest users.
    Creates a guest session if no user is logged in.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            # Allow as guest - session will be created if needed
            pass
        return f(*args, **kwargs)
    return decorated_function


def get_current_user():
    """
    Get the current user from the session.
    Returns User object if authenticated, None otherwise.
    """
    if 'user_id' in session:
        return db.session.get(User, session['user_id'])
    return None


def is_authenticated():
    """
    Check if user is authenticated.
    """
    return 'user_id' in session and session.get('authenticated', False)
