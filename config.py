# config.py
import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'utcho2025_proyecto_citas'
    SESSION_COOKIE_NAME = 'utcho_session'
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    DEBUG = False

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False