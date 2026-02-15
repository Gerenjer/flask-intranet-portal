from sqlalchemy import create_engine

from backend.settings.config import _config


DATABASE_URL = _config.SQLALCHEMY_DATABASE_URI

engine = create_engine(DATABASE_URL)