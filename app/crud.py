from sqlalchemy.orm import Session

from . import models, schemas


def create_speaker(db: Session, speaker: schemas.SpeakerCreate):
    db_speaker = models.Speaker(**speaker.model_dump())
    db.add(db_speaker)
    db.commit()
    db.refresh(db_speaker)
    return db_speaker


def get_speakers(db: Session):
    return db.query(models.Speaker).all()


def create_talk(db: Session, talk: schemas.TalkCreate):
    db_talk = models.Talk(**talk.model_dump())
    db.add(db_talk)
    db.commit()
    db.refresh(db_talk)
    return db_talk


def get_talks(db: Session):
    return db.query(models.Talk).all()