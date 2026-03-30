
    @app.route('/api/debug-env')
    def debug_env():
        import os
        return jsonify({
            'VERCEL': os.environ.get('VERCEL'),
            'VERCEL_ENV': os.environ.get('VERCEL_ENV'),
            'AWS_EXECUTION_ENV': os.environ.get('AWS_EXECUTION_ENV'),
            'REDIS_URL': os.environ.get('REDIS_URL'),
            'PYTHON_VERSION': sys.version
        })
