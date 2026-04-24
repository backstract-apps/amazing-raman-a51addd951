

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-dcb63d8d88db4f448ccc1d0e103bf30d-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcwMjM5NzIsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRiZWUxLWViMDEtNzc0Ny04NzQ1LWFmNzIwMWQ3YWMyZSJdfSwicnciOnsibnMiOlsiMDE5ZGJlZTEtZWIwMS03NzQ3LTg3NDUtYWY3MjAxZDdhYzJlIl19fSwicmlkIjoiYTBkZGQ0M2UtMmFkZS00NGQ4LWFlYjktZjUxZWEyYzhmNjlkIn0.fuwv6N73jyXoxfwthwi_d_-Y6_qmHBjWHBjKZecvLBwNRd3EkmIxMGXoNiv1yGPemdLeSfqkeumBLq0p5H9zBA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

