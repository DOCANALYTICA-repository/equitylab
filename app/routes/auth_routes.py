"""
Authentication routes for EquityLab
"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.models import User, UserProgress
from app.extensions import db
from datetime import datetime, timezone


auth_bp = Blueprint('auth', __name__)


def register_auth_routes(app):
    """Register authentication routes with the Flask app"""
    app.register_blueprint(auth_bp)


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
        """User registration"""
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            email = request.form.get('email', '').strip()
            
            # Validation
            if not username or not password:
                flash('Username and password are required', 'danger')
                return render_template('pages/register.html')
            
            if len(username) < 3:
                flash('Username must be at least 3 characters', 'danger')
                return render_template('pages/register.html')
            
            if len(password) < 6:
                flash('Password must be at least 6 characters', 'danger')
                return render_template('pages/register.html')
            
            # Check if username exists
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                flash('That username is already in use. Try a different one.', 'danger')
                return render_template('pages/register.html')
                
            # Check if email exists (if provided)
            if email:
                existing_email = User.query.filter_by(email=email).first()
                if existing_email:
                    flash('That email is already registered. Try logging in.', 'danger')
                    return render_template('pages/register.html')
            
            try:
                # Create user
                user = User(username=username, email=email if email else None)
                user.set_password(password)
                db.session.add(user)
                db.session.flush()  # Flush to populate user.id in the session
                
                # Create progress record
                progress = UserProgress(user_id=user.id)
                db.session.add(progress)
                
                # Log in the user and update login timestamp
                session['user_id'] = user.id
                session['username'] = user.username
                session['authenticated'] = True
                user.last_login = datetime.now(timezone.utc)
                
                # Commit all operations together in a single transaction
                db.session.commit()
                
                flash(f'Welcome to EquityLab, {username}!', 'success')
                return redirect(url_for('dashboard.dashboard'))
                
            except Exception as e:
                db.session.rollback()
                flash('An error occurred during registration. Please try again.', 'danger')
                return render_template('pages/register.html')
        
        return render_template('pages/register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
        """User login"""
        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            password = request.form.get('password', '')
            
            if not username or not password:
                flash('Username and password are required', 'danger')
                return render_template('pages/login.html')
            
            user = User.query.filter_by(username=username).first()
            
            if user and user.check_password(password):
                session['user_id'] = user.id
                session['username'] = user.username
                session['authenticated'] = True
                user.last_login = datetime.now(timezone.utc)
                db.session.commit()
                
                flash(f'Welcome back, {username}!', 'success')
                
                # Redirect to next page or dashboard
                next_page = request.args.get('next')
                return redirect(next_page if next_page else url_for('dashboard.dashboard'))
            else:
                flash('Incorrect credentials. Please try again.', 'danger')
        
        return render_template('pages/login.html')


@auth_bp.route('/logout')
def logout():
        """User logout"""
        if 'user_id' in session or 'authenticated' in session:
            session.clear()
            flash('You have been logged out. Your learning session is saved.', 'info')
        return redirect(url_for('analysis.landing'))


@auth_bp.route('/profile', methods=['GET', 'POST'])
def profile():
        """User profile and settings"""
        if 'user_id' not in session:
            flash('Please log in to view your profile', 'warning')
            return redirect(url_for('auth.login'))
        
        user = db.session.get(User, session['user_id'])
        if not user:
            session.clear()
            flash('Your session has expired. Please log in again.', 'warning')
            return redirect(url_for('auth.login'))
        
        if request.method == 'POST':
            # Update dark mode preference
            dark_mode = request.form.get('dark_mode') == 'on'
            user.dark_mode = dark_mode
            db.session.commit()
            flash('Settings updated successfully', 'success')
        
        return render_template('pages/profile.html', user=user)
