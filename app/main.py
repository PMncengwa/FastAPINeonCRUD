from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from . import models, schemas, crud
from .database import Base, engine, SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Neon CRUD API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Neon CRUD API is running"}


@app.post("/speakers", response_model=schemas.Speaker)
def create_speaker(speaker: schemas.SpeakerCreate, db: Session = Depends(get_db)):
    return crud.create_speaker(db, speaker)


@app.get("/speakers", response_model=list[schemas.Speaker])
def read_speakers(db: Session = Depends(get_db)):
    return crud.get_speakers(db)


@app.post("/talks", response_model=schemas.Talk)
def create_talk(talk: schemas.TalkCreate, db: Session = Depends(get_db)):
    return crud.create_talk(db, talk)


@app.get("/talks", response_model=list[schemas.Talk])
def read_talks(db: Session = Depends(get_db)):
    return crud.get_talks(db)