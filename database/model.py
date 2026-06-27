from sqlmodel import SQLModel, Field, Relationship
from typing import Optional
from datetime import datetime, timezone
from sqlalchemy import JSON

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    email: str = Field(unique=True)
    password: str

    saved_words: list["SavedWords"] = Relationship(back_populates="user")
    quiz_attempts: list["QuizAttempt"] = Relationship(back_populates="user")
    word_progress: list["UserWordProgress"] = Relationship(back_populates="user")

class Word(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    word: str = Field(index=True, unique=True)
    cerf: Optional[str] = Field(default=None)
    definition: Optional[str] = Field(default=None)
    antonym: Optional[str] = Field(default=None)
    synonym: Optional[str] = Field(default=None)
    example_usage: list[str] = Field(default=None, sa_type=JSON)

class SavedWords(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    word_id: int = Field(foreign_key="word.id")
    user: Optional[User] = Relationship(back_populates="saved_words")
    word: Optional[Word] = Relationship(back_populates="saved_words")

class QuizAttempt(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    word_id: int = Field(foreign_key="word.id")
    iscorrect: bool
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    user: Optional[User] = Relationship(back_populates="quiz_attempts")
    word: Optional[Word] = Relationship(back_populates="quiz_attempts")

class UserWordProgress(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id")
    word_id: int = Field(foreign_key="word.id")
    mastery_score: Optional[float] = Field(default=0.0)
    times_seen: Optional[int] = Field(default=0)
    times_correct: Optional[int] = Field(default=0)
    current_streak: Optional[int] = Field(default=0)
    last_reviewed: Optional[datetime] = Field(default=None)
    next_review: Optional[datetime] = Field(default=None)


