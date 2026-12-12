"""WSGI entry point for Gunicorn, Waitress, PythonAnywhere, and cloud hosts."""

from app import create_app

app = create_app()
application = app
