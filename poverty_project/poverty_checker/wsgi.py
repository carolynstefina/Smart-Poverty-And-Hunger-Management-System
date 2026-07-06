"""
wsgi.py  –  WSGI entry point.
Usage: gunicorn poverty_checker.wsgi:application
"""
from poverty_checker.settings import create_app
application = create_app()
