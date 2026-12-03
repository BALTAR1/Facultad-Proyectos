import os

SECRET_KEY = os.environ["FLASK_SECRET_KEY"]
SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///datos.db")
SQLALCHEMY_TRACK_MODIFICATIONS = False
