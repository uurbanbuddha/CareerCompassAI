from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid
from datetime import datetime

from . import models, schemas
from .database import engine, get_db, Base
from .ai_counselor import ai_counselor
from .career_data import get_salary_benchmark, get_in_demand_skills
from .config import settings

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="CareerCompass AI",
    description="AI Career Counselor for Indian Working Professionals (1-5 YOE)",
    version="1.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS + ["*"] if settings.ENVIRONMENT == "development" else settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ========== HEALTH CHECK ==========
@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "CareerCompass AI - Career Counselor API",
        "docs": "/api/docs",
        "version": "1.0.0"
    }

@app.get("/api/health", response_model=schemas.HealthCheck, tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": settings.API_VERSION,
        "timestamp": datetime.utcnow()
    }

# ========== USER ENDPOINTS ==========
@app.post("/api/users", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED, tags=["Users"])
async def create_user(user_data: schemas.UserCreate, db: Session = Depends(get_db)):
    """Create a new user"""
    user = models.User(
        id=str(uuid.uuid4()),
        email=user_data.email,
        name=user_data.name
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@app.get("/api/users/{user_id}", response_model=schemas.UserResponse, tags=["Users"])
async def get_user(user_id: str, db: Session = Depends(get_db)):
    """Get user by ID"""
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# ========== ASSESSMENT & ROADMAP ENDPOINTS ==========
@app.post("/api/assessment", response_model=schemas.RoadmapResponse, status_code=status.HTTP_201_CREATED, tags=["Assessment"])
async def submit_assessment(
    assessment_data: schemas.AssessmentCreate,
    user_id: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Submit career assessment and get AI-generated roadmap
    This is the main endpoint - submits assessment and returns personalized roadmap
    """
    # Create or get user
    if not user_id:
        user = models.User(id=str(uuid.uuid4()))
        db.add(user)
        db.commit()
        db.refresh(user)
        user_id = user.id

    # Save assessment
    assessment = models.Assessment(
        id=str(uuid.uuid4()),
        user_id=user_id,
        current_role=assessment_data.current_role,
        years_of_experience=assessment_data.years_of_experience,
        location=assessment_data.location,
        current_ctc=assessment_data.current_ctc,
        career_goals=assessment_data.career_goals,
        biggest_concern=assessment_data.biggest_concern,
        satisfaction_level=assessment_data.satisfaction_level,
        considering_mba=assessment_data.considering_mba,
        skills_to_develop=assessment_data.skills_to_develop,
        expert_question=assessment_data.expert_question,
        completed=True
    )
    db.add(assessment)
    db.commit()
    db.refresh(assessment)

    # Generate AI roadmap
    try:
        print(f"Generating roadmap for user {user_id}...")
        roadmap_data = ai_counselor.generate_career_roadmap(
            assessment_data.dict()
        )

        # Save roadmap
        roadmap = models.CareerRoadmap(
            id=str(uuid.uuid4()),
            user_id=user_id,
            assessment_id=assessment.id,
            current_analysis=roadmap_data["current_analysis"],
            career_paths=roadmap_data["career_paths"],
            recommended_skills=roadmap_data["recommended_skills"],
            next_steps=roadmap_data["next_steps"],
            six_month_goals=roadmap_data["six_month_goals"],
            challenges=roadmap_data["challenges"],
            resources=roadmap_data["resources"],
            ai_model_used="claude-sonnet-4"
        )
        db.add(roadmap)
        db.commit()
        db.refresh(roadmap)

        print(f"Roadmap generated successfully: {roadmap.id}")
        return roadmap

    except Exception as e:
        print(f"Error generating roadmap: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error generating roadmap: {str(e)}")

@app.get("/api/roadmap/{roadmap_id}", response_model=schemas.RoadmapResponse, tags=["Roadmap"])
async def get_roadmap(roadmap_id: str, db: Session = Depends(get_db)):
    """Get career roadmap by ID"""
    roadmap = db.query(models.CareerRoadmap).filter(models.CareerRoadmap.id == roadmap_id).first()
    if not roadmap:
        raise HTTPException(status_code=404, detail="Roadmap not found")
    return roadmap

@app.get("/api/user/{user_id}/roadmaps", response_model=List[schemas.RoadmapResponse], tags=["Roadmap"])
async def get_user_roadmaps(user_id: str, db: Session = Depends(get_db)):
    """Get all roadmaps for a user"""
    roadmaps = db.query(models.CareerRoadmap).filter(
        models.CareerRoadmap.user_id == user_id
    ).order_by(models.CareerRoadmap.created_at.desc()).all()
    return roadmaps

# ========== CHAT ENDPOINTS ==========
@app.post("/api/chat", response_model=schemas.ChatResponse, tags=["Chat"])
async def chat_with_counselor(
    message_data: schemas.ChatMessageCreate,
    user_id: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Chat with AI career counselor"""
    # Get or create session
    if message_data.session_id:
        session = db.query(models.ChatSession).filter(
            models.ChatSession.id == message_data.session_id
        ).first()
        if not session:
            raise HTTPException(status_code=404, detail="Chat session not found")
    else:
        # Create new session
        if not user_id:
            user = models.User(id=str(uuid.uuid4()))
            db.add(user)
            db.commit()
            user_id = user.id

        session = models.ChatSession(
            id=str(uuid.uuid4()),
            user_id=user_id
        )
        db.add(session)
        db.commit()

    # Save user message
    user_message = models.ChatMessage(
        id=str(uuid.uuid4()),
        session_id=session.id,
        role="user",
        content=message_data.message
    )
    db.add(user_message)
    db.commit()

    # Get user context from latest assessment
    user = db.query(models.User).filter(models.User.id == session.user_id).first()
    latest_assessment = db.query(models.Assessment).filter(
        models.Assessment.user_id == session.user_id
    ).order_by(models.Assessment.created_at.desc()).first()

    user_context = {}
    if latest_assessment:
        user_context = {
            "current_role": latest_assessment.current_role,
            "years_of_experience": latest_assessment.years_of_experience,
            "location": latest_assessment.location,
            "career_goals": latest_assessment.career_goals
        }

    # Get AI response
    try:
        # Get recent chat history (last 10 messages)
        history_messages = db.query(models.ChatMessage).filter(
            models.ChatMessage.session_id == session.id
        ).order_by(models.ChatMessage.created_at).limit(10).all()

        chat_history = [
            {"role": msg.role, "content": msg.content}
            for msg in history_messages[:-1]  # Exclude the just-added user message
        ]

        ai_response = ai_counselor.chat_response(
            user_message=message_data.message,
            user_context=user_context,
            chat_history=chat_history
        )

        # Save AI response
        assistant_message = models.ChatMessage(
            id=str(uuid.uuid4()),
            session_id=session.id,
            role="assistant",
            content=ai_response
        )
        db.add(assistant_message)
        db.commit()

        return {
            "session_id": session.id,
            "response": ai_response,
            "created_at": datetime.utcnow()
        }

    except Exception as e:
        print(f"Error in chat: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error in chat: {str(e)}")

@app.get("/api/chat/{session_id}/history", response_model=List[schemas.ChatMessageResponse], tags=["Chat"])
async def get_chat_history(session_id: str, limit: int = 50, db: Session = Depends(get_db)):
    """Get chat history for a session"""
    messages = db.query(models.ChatMessage).filter(
        models.ChatMessage.session_id == session_id
    ).order_by(models.ChatMessage.created_at).limit(limit).all()
    return messages

# ========== SALARY DATA ENDPOINTS ==========
@app.get("/api/salary-data", tags=["Market Data"])
async def get_salary_data(
    role: str,
    yoe: str,
    location: str
):
    """Get salary benchmark for given parameters"""
    benchmark = get_salary_benchmark(role, yoe, location)
    if benchmark['median'] == 0:
        return {
            "message": "Salary data not available for these parameters",
            "role": role,
            "years_of_experience": yoe,
            "location": location
        }
    return {
        "role": role,
        "years_of_experience": yoe,
        "location": location,
        **benchmark
    }

@app.get("/api/skills/trending", tags=["Market Data"])
async def get_trending_skills(limit: int = 10):
    """Get top trending skills in Indian job market"""
    return {
        "skills": get_in_demand_skills(limit=limit),
        "last_updated": "2024-01-15",
        "source": "Job posting analysis"
    }

# ========== ERROR HANDLERS ==========
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return {"detail": "Resource not found", "code": "NOT_FOUND"}

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return {"detail": "Internal server error", "code": "INTERNAL_ERROR"}

# Run with: uvicorn app.main:app --reload --port 8000
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
