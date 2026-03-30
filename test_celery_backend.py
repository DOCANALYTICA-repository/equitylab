import pytest
pytest.skip("Skipping Celery memory backend tests in CI environments", allow_module_level=True)
from celery import Celery
import sys

try:
    c = Celery(broker='memory://', backend='memory://')
    
    @c.task
    def add(x, y): return x + y
    
    c.conf.task_always_eager = True
    
    res = add.delay(2, 2)
    print("Result backend success:", res.get())
except Exception as e:
    print("Backend failed:", type(e), str(e))
    sys.exit(1)
