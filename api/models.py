"""
SQLAlchemy database models
"""
from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey, Boolean, Text, Enum as SQLEnum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import uuid
from datetime import datetime
import enum

Base = declarative_base()


class User(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    email = Column(String(255), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    plan = Column(String(50), default="free")  # free, pro, enterprise
    daily_scan_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    # Relationships
    goals = relationship("UserGoals", back_populates="user", uselist=False)
    meal_logs = relationship("MealLog", back_populates="user")
    weight_logs = relationship("WeightLog", back_populates="user")
    feedback = relationship("Feedback", back_populates="user")


class UserGoals(Base):
    __tablename__ = "user_goals"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), unique=True, nullable=False)
    calories_target = Column(Integer, default=2100)
    protein_target = Column(Integer, default=150)
    carbs_target = Column(Integer, default=250)
    fat_target = Column(Integer, default=70)
    fiber_target = Column(Integer, default=25)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship
    user = relationship("User", back_populates="goals")


class MealLog(Base):
    __tablename__ = "meal_logs"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    meal_type = Column(String(50), nullable=False)  # breakfast, lunch, dinner, snack
    scanned_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    image_url = Column(String(500), nullable=True)
    notes = Column(Text, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="meal_logs")
    items = relationship("MealItem", back_populates="meal_log", cascade="all, delete-orphan")


class MealItem(Base):
    __tablename__ = "meal_items"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    meal_id = Column(String(36), ForeignKey("meal_logs.id"), nullable=False)
    food_class = Column(String(255), nullable=False)
    confidence = Column(Float, nullable=False)
    estimated_grams = Column(Float, nullable=False)
    
    # Nutrition values
    calories = Column(Integer, nullable=False)
    protein_g = Column(Float, nullable=False)
    carbs_g = Column(Float, nullable=False)
    fat_g = Column(Float, nullable=False)
    fiber_g = Column(Float, nullable=False)
    sugar_g = Column(Float, default=0)
    sodium_mg = Column(Integer, default=0)
    
    # Bounding box
    bbox_x1 = Column(Float, nullable=False)
    bbox_y1 = Column(Float, nullable=False)
    bbox_x2 = Column(Float, nullable=False)
    bbox_y2 = Column(Float, nullable=False)
    
    user_corrected = Column(Boolean, default=False)
    
    # Relationship
    meal_log = relationship("MealLog", back_populates="items")


class WeightLog(Base):
    __tablename__ = "weight_logs"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False, index=True)
    weight_kg = Column(Float, nullable=False)
    logged_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship
    user = relationship("User", back_populates="weight_logs")


class Feedback(Base):
    __tablename__ = "feedback"
    
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=False)
    meal_item_id = Column(String(36), ForeignKey("meal_items.id"), nullable=True)
    original_class = Column(String(255), nullable=False)
    corrected_class = Column(String(255), nullable=False)
    original_grams = Column(Float, nullable=True)
    corrected_grams = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    # Relationship
    user = relationship("User", back_populates="feedback")
