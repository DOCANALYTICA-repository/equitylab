"""
EquityLab - Flask Application Factory
A data-driven web application for explainable stock analysis in Indian markets.
"""
import logging
import sys
import os
from flask import Flask

# Import extensions
from app.extensions import cache, make_celery, db, migrate

# Import route blueprints
from app.routes.auth_routes import auth_bp
from app.routes.analysis_routes import analysis_bp
from app.routes.dashboard_routes import dashboard_bp
from app.routes.learning_routes import learning_bp
from app.routes.learning_agile import agile_bp


def _should_bootstrap_schema(app: Flask) -> bool:
    """
    Decide whether the application should auto-create database tables.

    This keeps local/test environments convenient while avoiding unconditional
    schema creation in production-like deployments where migrations should own
    the database lifecycle.
    """
    if os.environ.get('DISABLE_DB_BOOTSTRAP') == '1':
        return False

    if app.config.get('TESTING') or os.environ.get('CI') or os.environ.get('PYTEST_CURRENT_TEST'):
        return True

    database_url = app.config.get('SQLALCHEMY_DATABASE_URI', '') or ''
    if database_url.startswith('sqlite:'):
        return True

    return os.environ.get('AUTO_CREATE_DB') == '1'


def create_app():
    """
    Application factory function to create and configure the Flask app.
    
    Returns:
        Flask: Configured Flask application instance
    """
    # Detect serverless environment reliably
    is_serverless = any([
        os.environ.get('VERCEL') == '1',
        os.environ.get('VERCEL_ENV'),
        os.environ.get('VERCEL_URL'),
        os.environ.get('AWS_EXECUTION_ENV')
    ])

    # Testing envs may render serverless paths inappropriate (memory backend issues).
    # If CI or PyTest is detected, force non-serverless mode to enable eager execution
    # and avoid Celery backend imports during tests.
    if os.environ.get('CI') or os.environ.get('PYTEST_CURRENT_TEST'):
        is_serverless = False
    # Extra guard for pytest environments: explicitly disable serverless to avoid memory backend
    if 'pytest' in sys.modules:
        is_serverless = False

    app = Flask(
        __name__,
        static_folder='static',
        static_url_path='/static',
        template_folder='templates',
        instance_path='/tmp/instance' if is_serverless else None
    )
    
    # Basic configuration
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['DEBUG'] = True
    app.config['SEND_FILE_MAX_AGE_DEFAULT'] = 0  # Disable caching in development
    
    # Database configuration
    # Local/test environments may use sqlite, but serverless deployments must
    # be pointed at Supabase/Postgres explicitly so writes are durable.
    database_url = os.environ.get('DATABASE_URL')
    if database_url:
        # Resolve Vercel Supabase integration region mismatch:
        # The Supabase tenant besfkadonjlxozksryjr resides in Tokyo (ap-northeast-1).
        # Vercel's integration may inject a geographically close pooler (like ap-south-1 for India),
        # which fails because the tenant does not exist on that pooler.
        if 'besfkadonjlxozksryjr' in database_url and 'pooler.supabase.com' in database_url:
            import re
            # Match any aws-X-YYYY.pooler.supabase.com host and replace with Tokyo pooler
            database_url = re.sub(
                r'aws-\d+-[a-z0-9-]+.pooler.supabase.com',
                'aws-0-ap-northeast-1.pooler.supabase.com',
                database_url
            )
    if not database_url:
        if is_serverless:
            raise RuntimeError(
                'DATABASE_URL is required in serverless deployments. '
                'Set it to the Supabase/Postgres connection string in Vercel.'
            )
        else:
            database_url = 'sqlite:///equitylab.db'

    if is_serverless and database_url.startswith('sqlite:'):
        raise RuntimeError(
            'Serverless deployments must not use sqlite. '
            'Configure DATABASE_URL to point at Supabase/Postgres.'
        )

    # SQLAlchemy requires "postgresql://" not "postgres://"
    if database_url.startswith('postgres://'):
        database_url = database_url.replace('postgres://', 'postgresql://', 1)

    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # For Supabase / remote Postgres: use NullPool to avoid idle connection issues
    if database_url.startswith('postgresql'):
        from sqlalchemy.pool import NullPool
        app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
            'poolclass': NullPool,
            'connect_args': {'connect_timeout': 10},
        }

    # Initialize database
    db.init_app(app)
    migrate.init_app(app, db)

    with app.app_context():
        if _should_bootstrap_schema(app):
            db.create_all()
        else:
            logging.getLogger(__name__).info(
                "Database schema bootstrap skipped; use migrations for non-local deployments."
            )
        
    # Configure Celery (serverless/test-safe mode)
    # In serverless/CI/test environments, disable Celery entirely and run synchronously
    has_redis = bool(os.environ.get('REDIS_URL'))
    if is_serverless or not has_redis or os.environ.get('CI') or os.environ.get('PYTEST_CURRENT_TEST') or ('pytest' in sys.modules):
        app.config['DISABLE_CELERY'] = True
        class _DummyCelery:
            def AsyncResult(self, task_id):
                class _R:
                    state = 'SUCCESS'
                    info = {'message': 'completed', 'current': 1, 'total': 1}
                return _R()
        celery = _DummyCelery()
    else:
        app.config['DISABLE_CELERY'] = False
        app.config['broker_url'] = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')
        app.config['result_backend'] = os.environ.get('REDIS_URL', 'redis://localhost:6379/1')
        celery = make_celery(app)
    
    # Configure Cache
    if is_serverless:
        app.config['CACHE_TYPE'] = 'SimpleCache'
        app.config.pop('CACHE_REDIS_URL', None)
    else:
        app.config['CACHE_TYPE'] = 'RedisCache'
        app.config['CACHE_REDIS_URL'] = os.environ.get('REDIS_URL', 'redis://localhost:6379/2')
    app.config['CACHE_DEFAULT_TIMEOUT'] = 3600
    cache.init_app(app)
    
    # Configure logging
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)
    
    # Register all route blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(analysis_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(agile_bp)
    
    return app


# Create the app instance
app = create_app()
