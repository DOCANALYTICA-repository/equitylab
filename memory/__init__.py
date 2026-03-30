"""Minimal in-process Celery memory backend shim
This is a tiny compatibility layer to satisfy tests that import the 'memory' backend
when Celery is configured with memory:// in serverless environments.

Note: This is NOT a full replacement for Celery memory backend. It only implements
the minimal interface used by tests in this repo to avoid 500s due to missing
memory backend module during import-time.
"""

from celery.backends.base import BaseBackend


class Backend(BaseBackend):
    """Backward-compatible alias for Celery to locate the backend class."""
    def __init__(self, app=None, url=None):
        super().__init__(app)
        self._store = {}

    def store_result(self, task_id, result, status, traceback=None, **kwargs):
        self._store[task_id] = {
            'result': result,
            'status': status,
            'traceback': traceback,
        }

    def get_result(self, task_id):
        data = self._store.get(task_id)
        if not data:
            return None
        return data.get('result')

    def _maybe_raise(self, *args, **kwargs):  # pragma: no cover
        return None

    @property
    def cheq(self):  # pragma: no cover
        return None

class MemoryBackend(Backend):  # alias for compatibility with Celery's memory backend name
    pass

    """A super-lightweight in-memory backend stubbing Celery's interface."""

    def __init__(self, app=None, url=None):
        super().__init__(app)
        self._store = {}

    def _store_result(self, task_id, result, status, traceback=None, request=None, **kwargs):
        self._store[task_id] = {
            'result': result,
            'status': status,
            'traceback': traceback,
        }

    def store_result(self, task_id, result, status, traceback=None, **kwargs):
        self._store[task_id] = {
            'result': result,
            'status': status,
            'traceback': traceback,
        }

    def get_result(self, task_id):
        data = self._store.get(task_id)
        if not data:
            return None
        return data.get('result')

    def _maybe_raise(self, *args, **kwargs):
        # No exceptions in this shim
        return None

    # Celery expects some convenience properties; provide minimal compliance
    @property
    def cheq(self):  # pragma: no cover
        return None
