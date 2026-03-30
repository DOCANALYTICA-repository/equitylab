from flask import Flask
from celery import Celery

app = Flask(__name__)
app.config['broker_url'] = 'memory://'
app.config['result_backend'] = 'cache+memory://'
app.config['task_always_eager'] = True

c = Celery(__name__)
c.conf.update(app.config)

print("broker_url:", c.conf.broker_url)
print("result_backend:", c.conf.result_backend)
print("task_always_eager:", c.conf.task_always_eager)
