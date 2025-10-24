from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Ganti 'user', 'password', 'host', dan 'database_name' sesuai dengan konfigurasi MySQL Anda.
# SQLALCHEMY_DATABASE_URL = "mysql+mysqlconnector://user:password@host/campus_events"

# URL untuk SQLite (jika Anda lebih memilih SQLite)
SQLALCHEMY_DATABASE_URL = "sqlite:///./campus_events.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()