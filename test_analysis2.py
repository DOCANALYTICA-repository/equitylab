import json
import logging
import sys

from app import create_app
from app.tasks import run_analysis_task
from app.extensions import celery

logging.basicConfig(level=logging.ERROR)

def main():
    import os
    os.environ['VERCEL'] = '1'
    app = create_app()
    with app.app_context():
        # Set eager
        celery.conf.task_always_eager = True
        print("Running analysis task eagerly...")
        res = run_analysis_task.delay("RELIANCE.NS", ["fundamental", "technical"], {'roe': 50})
        
        print("Task state:", res.state)
        data = res.result
        
        from flask import jsonify
        try:
            with app.test_request_context():
                output = jsonify(data)
                print("jsonify succeeded!")
        except Exception as e:
            print("jsonify failed:", type(e), str(e))

if __name__ == '__main__':
    main()
