"""
EquityLab - Application Entry Point
Main entry point for running the Flask application.
Supabase PostgreSQL Migration: ACTIVE (Tokyo/Mumbai Pooler)
"""
import os
from pathlib import Path

# Load .env before the app factory runs so DATABASE_URL etc. are available
_env_path = Path(__file__).parent / '.env'
if _env_path.exists():
    try:
        from dotenv import load_dotenv
        load_dotenv(_env_path)
    except ImportError:
        # Manually parse if python-dotenv not installed
        for line in _env_path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith('#') and '=' in line:
                k, _, v = line.partition('=')
                os.environ.setdefault(k.strip(), v.strip())

from app import app  # noqa: E402 — import after env is loaded


if __name__ == '__main__':
    # Run the Flask application in debug mode
    app.run(
        debug=True,
        host='127.0.0.1',
        port=5000
    )

