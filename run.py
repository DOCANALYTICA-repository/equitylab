"""
EquityLab - Application Entry Point
Main entry point for running the Flask application.
"""
from app import app


if __name__ == '__main__':
    # Run the Flask application in debug mode
    app.run(
        debug=True,
        host='127.0.0.1',
        port=5000
    )
