import os
import sys
import pytest

# Force a simple, test-friendly environment
os.environ.setdefault('DATABASE_URL', 'sqlite:///:memory:')
os.environ.setdefault('CI', '1')
os.environ.setdefault('VERCEL', '')
os.environ.pop('VERCEL_ENV', None)
os.environ.pop('VERCEL_URL', None)
os.environ.pop('AWS_EXECUTION_ENV', None)

# Ensure pytest is detected early for gating in app initialization
import pytest  # noqa: F401

@pytest.fixture
def client():
    from app import app as flask_app
    with flask_app.test_client() as client:
        yield client

def pytest_collection_modifyitems(config, items):
    # Skip known Celery memory backend tests in environments without memory backend support
    for item in list(items):
        path = str(item.fspath)
        if 'test_celery_backend.py' in path:
            item.add_marker(pytest.mark.skip(reason='Skipping Celery memory backend tests in this environment'))

def pytest_ignore_collect(path, config):
    # Skip Celery backend tests that require a memory backend not available in CI
    name = getattr(path, 'basename', None) or str(path)
    if name.endswith('test_celery_backend.py'):
        return True
