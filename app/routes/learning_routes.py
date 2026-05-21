"""
Learning routes for EquityLab
"""
from flask import Blueprint, render_template, request, jsonify, session

from app.models import User, UserProgress, QuizAttempt
from app.services.attribution import QuizGenerator
from app.auth import login_required
from app.extensions import db


learning_bp = Blueprint('learning', __name__)
ALLOWED_TOPICS = {'industry', 'fundamental', 'technical'}
ALLOWED_DIFFICULTIES = {'beginner', 'intermediate'}


def register_learning_routes(app):
    """Register learning routes with the Flask app"""
    app.register_blueprint(learning_bp)


@learning_bp.route('/learn')
@login_required
def learn():
        """Learning hub with categorized quizzes"""
        user = None
        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
        
        # Quiz data organized by category
        quiz_categories = {
            'industry': {
                'name': 'Industry Analysis',
                'difficulty': 'Beginner',
                'questions': 2,
                'description': 'Learn about industry context, cyclicality, and sector norms'
            },
            'fundamental': {
                'name': 'Fundamental Metrics',
                'difficulty': 'Beginner',
                'questions': 3,
                'description': 'Master P/E ratios, ROIC, revenue growth, and financial health'
            },
            'technical': {
                'name': 'Technical Indicators',
                'difficulty': 'Intermediate',
                'questions': 2,
                'description': 'Understand RSI, moving averages, and price patterns'
            }
        }
        
        # Get user's quiz performance if logged in
        quiz_performance = {}
        if user:
            for category in quiz_categories.keys():
                attempts = QuizAttempt.query.filter_by(user_id=user.id, section=category).count()
                correct = QuizAttempt.query.filter_by(user_id=user.id, section=category, is_correct=True).count()
                quiz_performance[category] = {
                    'attempts': attempts,
                    'correct': correct,
                    'accuracy': round((correct / attempts * 100) if attempts > 0 else 0, 1)
                }
        
        return render_template('pages/learn.html', user=user, categories=quiz_categories, performance=quiz_performance)


@learning_bp.route('/learn/quiz')
@login_required
def quiz():
        """Interactive quiz page"""
        user = None
        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
        
        topic = request.args.get('topic', 'fundamental')
        difficulty = request.args.get('difficulty', 'beginner')
        
        # Validate topic
        valid_topics = ['industry', 'fundamental', 'technical']
        if topic not in valid_topics:
            topic = 'fundamental'
        
        # Validate difficulty
        valid_difficulties = ['beginner', 'intermediate']
        if difficulty not in valid_difficulties:
            difficulty = 'beginner'
        
        return render_template('pages/quiz.html', user=user, topic=topic, difficulty=difficulty)


@learning_bp.route('/api/generate-quiz', methods=['POST'])
@login_required
def api_generate_quiz():
        """Generate a quiz using GenAI"""
        data = request.get_json(silent=True) or {}
        topic = str(data.get('topic', 'fundamental')).strip().lower()
        difficulty = str(data.get('difficulty', 'beginner')).strip().lower()

        if topic not in ALLOWED_TOPICS:
            return jsonify({
                'error': 'Invalid quiz topic',
                'allowed_topics': sorted(ALLOWED_TOPICS)
            }), 400

        if difficulty not in ALLOWED_DIFFICULTIES:
            return jsonify({
                'error': 'Invalid quiz difficulty',
                'allowed_difficulties': sorted(ALLOWED_DIFFICULTIES)
            }), 400
        
        # Get user context if logged in
        context = None
        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
            if user:
                # Get user's recent analyses for context
                from app.models import AnalysisHistory
                recent_analyses = AnalysisHistory.query.filter_by(user_id=user.id).order_by(AnalysisHistory.run_at.desc()).limit(5).all()
                if recent_analyses:
                    context = {
                        'recent_tickers': [a.ticker for a in recent_analyses]
                    }
        
        # Generate quiz
        quiz_gen = QuizGenerator()
        questions = quiz_gen.generate_quiz(topic, difficulty, context)
        
        return jsonify({'questions': questions})


@learning_bp.route('/api/submit-quiz-answer', methods=['POST'])
@login_required
def api_submit_quiz_answer():
        """Submit a quiz answer and track it"""
        data = request.get_json(silent=True) or {}
        topic = str(data.get('topic', '')).strip().lower()
        if topic not in ALLOWED_TOPICS:
            return jsonify({
                'success': False,
                'error': 'Invalid quiz topic',
                'allowed_topics': sorted(ALLOWED_TOPICS)
            }), 400

        try:
            question_index = int(data.get('question_index'))
            selected_answer = int(data.get('selected_answer'))
            correct_answer = int(data.get('correct_answer'))
        except (TypeError, ValueError):
            return jsonify({
                'success': False,
                'error': 'Question index and answers must be numeric.'
            }), 400
        
        if question_index < 0 or selected_answer < 0 or correct_answer < 0 or question_index > 100 or selected_answer > 10 or correct_answer > 10:
            return jsonify({
                'success': False,
                'error': 'Parameters out of bounds.'
            }), 400

        is_correct = (selected_answer == correct_answer)
        
        if 'user_id' in session:
            user = db.session.get(User, session['user_id'])
            if user:
                # Track quiz attempt in database
                progress = UserProgress.query.filter_by(user_id=user.id).first()
                if not progress:
                    progress = UserProgress(user_id=user.id)
                    db.session.add(progress)
                
                progress.quiz_total_attempts += 1
                if is_correct:
                    progress.quiz_correct_answers += 1
                
                # Store individual attempt
                attempt = QuizAttempt(
                    user_id=user.id,
                    section=topic,
                    question_key=f"{topic}_q{question_index}",
                    selected_answer=selected_answer,
                    is_correct=is_correct
                )
                db.session.add(attempt)
                db.session.commit()
                
                return jsonify({
                    'success': True,
                    'is_correct': is_correct,
                    'total_attempts': progress.quiz_total_attempts,
                    'accuracy': progress.get_quiz_accuracy()
                })
        else:
            # Guest user - no persistence
            return jsonify({
                'success': True,
                'is_correct': is_correct,
                'guest': True
            })
