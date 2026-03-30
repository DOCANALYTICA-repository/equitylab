from celery import Celery

app_config = {
    'broker_url': 'memory://',
    'result_backend': 'cache+memory://',
    'task_always_eager': True
}

c = Celery(__name__)
c.conf.update(app_config)

print("broker_url:", c.conf.broker_url)
print("result_backend:", c.conf.result_backend)
print("task_always_eager:", c.conf.task_always_eager)
