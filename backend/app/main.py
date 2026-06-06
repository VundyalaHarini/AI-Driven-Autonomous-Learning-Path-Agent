from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import json
import uvicorn

from database.db import get_db, engine
from database.models import Base, User, LearningPath
from ai_engine.llm_model import generate_learning_path
from ai_engine.skill_gap import analyze_gap, required_skills

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Learning Path Agent", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "AI Learning Path Agent API",
        "status": "running",
        "endpoints": {
            "generate": "/generate-learning-path?goal=AI Engineer&skills=python,ml",
            "careers": "/available-careers"
        }
    }

@app.get("/available-careers")
def get_available_careers():
    """Return list of available career paths"""
    return {
        "careers": list(required_skills.keys()),
        "count": len(required_skills)
    }

@app.post("/generate-learning-path")
def generate_learning_path_api(
    goal: str = Query(..., description="Career goal"),
    skills: str = Query(..., description="Comma-separated skills"),
    db: Session = Depends(get_db)
):
    """
    Generate learning path based on goal and skills
    """
    try:
        # Convert skills string to list
        skill_list = [s.strip() for s in skills.split(",")]
        
        # Analyze skill gap
        missing_skills = analyze_gap(goal, skill_list)
        
        # Generate learning path using LLM
        roadmap = generate_learning_path(goal, ", ".join(skill_list))
        
        # Create user
        user = User(
            name="Student",
            goal=goal,
            skills=json.dumps(skill_list)
        )
        db.add(user)
        db.flush()
        
        # Save learning path
        learning_path = LearningPath(
            user_id=user.id,
            goal=goal,
            roadmap=roadmap,
            missing_skills=json.dumps(missing_skills)
        )
        db.add(learning_path)
        db.commit()
        
        return {
            "skill_gap": missing_skills,
            "learning_path": roadmap,
            "user_id": user.id,
            "path_id": learning_path.id
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)