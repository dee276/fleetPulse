import os
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

def db_uri():
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        return database_url

    return "sqlite:///fleetpulse.db"
