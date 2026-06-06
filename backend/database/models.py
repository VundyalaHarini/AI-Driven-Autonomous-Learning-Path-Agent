from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func
import json

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    goal = Column(String)
    skills = Column(Text)  # Store as JSON string
    created_at = Column(DateTime, server_default=func.now())
    
    def get_skills_list(self):
        return json.loads(self.skills) if self.skills else []

class LearningPath(Base):
    __tablename__ = "learning_paths"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    goal = Column(String)
    roadmap = Column(Text)
    missing_skills = Column(Text)  # Store as JSON string
    created_at = Column(DateTime, server_default=func.now())