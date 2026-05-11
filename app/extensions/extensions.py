from celery import Celery
from flask_caching import Cache
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

# Define cache and celery instances before app to avoid circular imports
cache = Cache()
celery = Celery(__name__)
db = SQLAlchemy()
migrate = Migrate()

def make_celery(app):
    """Factory to configure and bind celery to the Flask app context."""
    celery.conf.update(app.config)

    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)

    celery.Task = ContextTask
    return celery
