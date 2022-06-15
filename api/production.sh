#!/usr/bin/env python3
FLASK_ENV=production gunicorn -c gunicorn_config.py wsgi:manage