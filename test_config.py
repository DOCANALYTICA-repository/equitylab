import os
os.environ['VERCEL'] = '1'

from app import create_app
app = create_app()

from app.extensions import celery
print("task_always_eager:", getattr(celery.conf, 'task_always_eager', False))
print("CELERY_TASK_ALWAYS_EAGER:", getattr(celery.conf, 'CELERY_TASK_ALWAYS_EAGER', False))
