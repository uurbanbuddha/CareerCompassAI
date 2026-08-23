from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base
import uuid

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String, unique=True, nullable=True)
    name = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    assessments = relationship("Assessment", back_populates="user")
    chat_sessions = relationship("ChatSession", back_populates="user")
    roadmaps = relationship("CareerRoadmap", back_populates="user")


class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))

    # Assessment Data
    current_role = Column(String)
    years_of_experience = Column(String)
    location = Column(String)
    current_ctc = Column(String, nullable=True)
    career_goals = Column(JSON)  # List of goals
    biggest_concern = Column(Text)
    satisfaction_level = Column(Integer)  # 1-10
    considering_mba = Column(String)
    skills_to_develop = Column(JSON)  # List of skills
    expert_question = Column(Text, nullable=True)

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed = Column(Boolean, default=True)

    # Relationships
    user = relationship("User", back_populates="assessments")
    roadmap = relationship("CareerRoadmap", back_populates="assessment", uselist=False)


class CareerRoadmap(Base):
    __tablename__ = "career_roadmaps"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))
    assessment_id = Column(String, ForeignKey("assessments.id"))

    # AI Generated Content
    current_analysis = Column(Text)
    career_paths = Column(JSON)  # List of career path objects
    recommended_skills = Column(JSON)  # List of skill objects
    next_steps = Column(JSON)  # List of action items
    six_month_goals = Column(JSON)
    challenges = Column(JSON)
    resources = Column(JSON)

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    ai_model_used = Column(String, default="claude-sonnet-4")

    # Relationships
    user = relationship("User", back_populates="roadmaps")
    assessment = relationship("Assessment", back_populates="roadmap")


class ChatSession(Base):
    __tablename__ = "chat_sessions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"))

    created_at = Column(DateTime(timezone=True), server_default=func.now())
    last_message_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    user = relationship("User", back_populates="chat_sessions")
    messages = relationship("ChatMessage", back_populates="session")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String, ForeignKey("chat_sessions.id"))

    role = Column(String)  # "user" or "assistant"
    content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    session = relationship("ChatSession", back_populates="messages")


class SalaryData(Base):
    __tablename__ = "salary_data"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))

    role = Column(String)
    years_of_experience = Column(String)
    location = Column(String)
    company_type = Column(String)  # startup/product/service/mnc

    min_salary = Column(Float)
    median_salary = Column(Float)
    max_salary = Column(Float)
    currency = Column(String, default="INR")

    # Metadata
    data_source = Column(String)
    last_updated = Column(DateTime(timezone=True), server_default=func.now())
    sample_size = Column(Integer, nullable=True)
