from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# ============= USER SCHEMAS =============

class UserCreate(BaseModel):
    email: Optional[EmailStr] = None
    name: Optional[str] = None

class UserResponse(BaseModel):
    id: str
    email: Optional[str]
    name: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ============= ASSESSMENT SCHEMAS =============

class AssessmentCreate(BaseModel):
    current_role: str
    years_of_experience: str
    location: str
    current_ctc: Optional[str] = None
    career_goals: List[str]
    biggest_concern: str
    satisfaction_level: int = Field(ge=1, le=10)
    considering_mba: str
    skills_to_develop: List[str]
    expert_question: Optional[str] = None

class AssessmentResponse(BaseModel):
    id: str
    user_id: str
    current_role: str
    years_of_experience: str
    location: str
    current_ctc: Optional[str]
    career_goals: List[str]
    biggest_concern: str
    satisfaction_level: int
    considering_mba: str
    skills_to_develop: List[str]
    expert_question: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True


# ============= CAREER PATH SCHEMAS =============

class CareerPathOption(BaseModel):
    title: str
    description: str
    timeline: str
    salary_trajectory: str
    pros: List[str]
    cons: List[str]

class SkillRecommendation(BaseModel):
    skill: str
    priority: str  # High/Medium/Low
    why: str
    how: str

class CareerRoadmapData(BaseModel):
    current_analysis: str
    career_paths: List[CareerPathOption]
    recommended_skills: List[SkillRecommendation]
    next_steps: List[str]
    six_month_goals: List[str]
    challenges: List[str]
    resources: List[Dict[str, str]]

class RoadmapResponse(BaseModel):
    id: str
    user_id: str
    assessment_id: str
    current_analysis: str
    career_paths: List[Dict[str, Any]]
    recommended_skills: List[Dict[str, Any]]
    next_steps: List[str]
    six_month_goals: List[str]
    challenges: List[str]
    resources: List[Dict[str, Any]]
    created_at: datetime

    class Config:
        from_attributes = True


# ============= CHAT SCHEMAS =============

class ChatMessageCreate(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatMessageResponse(BaseModel):
    role: str
    content: str
    created_at: datetime

    class Config:
        from_attributes = True

class ChatResponse(BaseModel):
    session_id: str
    response: str
    created_at: datetime


# ============= SALARY DATA SCHEMAS =============

class SalaryBenchmark(BaseModel):
    role: str
    years_of_experience: str
    location: str
    min_salary: float
    median_salary: float
    max_salary: float
    currency: str = "INR"

class SalaryQueryParams(BaseModel):
    role: str
    yoe: str
    location: str


# ============= GENERAL SCHEMAS =============

class HealthCheck(BaseModel):
    status: str
    version: str
    timestamp: datetime

class ErrorResponse(BaseModel):
    detail: str
    code: Optional[str] = None
