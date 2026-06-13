

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9e89692a75aa4279bd16ba33cffb76c1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODEzNDUwMDcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVjMDZmLWFmMDEtNzI3ZC1iYWVlLWQ0MDFlODExNzNhZSJdfSwicnciOnsibnMiOlsiMDE5ZWMwNmYtYWYwMS03MjdkLWJhZWUtZDQwMWU4MTE3M2FlIl19fSwicmlkIjoiMTBlOWM1Y2YtZmIxZC00ODU2LTk5YzQtMTdkYzU0ZDZkOTM3In0.XgMBvU93VQPhz2hZL7tGmizNDiGTxSbXcEmeKGJrES0J9ToF2vDz0qN9wRswsWZBxlNooFMjcMbgr9Z8wueRAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

