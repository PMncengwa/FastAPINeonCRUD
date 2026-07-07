from pydantic import BaseModel


class SpeakerBase(BaseModel):
    name: str
    bio: str


class SpeakerCreate(SpeakerBase):
    pass


class Speaker(SpeakerBase):
    id: int

    class Config:
        from_attributes = True


class TalkBase(BaseModel):
    title: str
    description: str
    speaker_id: int


class TalkCreate(TalkBase):
    pass


class Talk(TalkBase):
    id: int

    class Config:
        from_attributes = True