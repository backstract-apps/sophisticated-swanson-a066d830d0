

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-cb058b0a1c3a4a2a8489dceb993c5a4c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ3MDQ1NDUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzNGEyLTMyMDEtNzg1NS1hOTMwLTFjMGI3MGUwZmMzMCJdfSwicnciOnsibnMiOlsiMDE5ZDM0YTItMzIwMS03ODU1LWE5MzAtMWMwYjcwZTBmYzMwIl19fSwicmlkIjoiYTI3M2Y0NWMtOGJlNC00OGQzLThjOTctZWFlMDdiOGJjNjIxIn0.owvVnbp39p1nmb2jK-fiuG6KWrDVqmN4w42DVYc5C1GKT3XvSqD5roiXBow8Gd7osqBOgW3qBoIZ7zc4KjlJCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

