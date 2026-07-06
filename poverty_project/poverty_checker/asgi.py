"""
asgi.py  –  ASGI entry point.
Usage: uvicorn poverty_checker.asgi:application
"""
from asgiref.wsgi import WsgiToAsgi
from poverty_checker.settings import create_app
application = WsgiToAsgi(create_app())
