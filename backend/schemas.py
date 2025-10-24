from pydantic import BaseModel
from datetime import date
from typing import Optional

# Skema untuk Event
class EventBase(BaseModel):
    title: str
    date: date
    location: str
    quota: int

class EventCreate(EventBase):
    pass

class Event(EventBase):
    id: int

    class Config:
        orm_mode = True

# Skema untuk Participant
class ParticipantBase(BaseModel):
    name: str
    email: str
    event_id: int

class ParticipantCreate(ParticipantBase):
    pass

class Participant(ParticipantBase):
    id: int

    class Config:
        orm_mode = True

# Skema untuk login admin (Bonus)
class UserLogin(BaseModel):
    username: str
    password: str

# Skema untuk Token (Bonus)
class Token(BaseModel):
    access_token: str
    token_type: str