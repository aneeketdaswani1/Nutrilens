"""
Pydantic schemas for FastAPI
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List, Dict, Any
from enum import Enum


# Enums
class PlanEnum(str, Enum):
    FREE = "free"
    PRO = "pro"
    ENTERPRISE = "enterprise"


class MealTypeEnum(str, Enum):
    BREAKFAST = "breakfast"
    LUNCH = "lunch"
    DINNER = "dinner"
    SNACK = "snack"


# Authentication
class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    name: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# User
class UserGoals(BaseModel):
    calories_target: int = 2100
    protein_target: int = 150
    carbs_target: int = 250
    fat_target: int = 70
    fiber_target: int = 25


class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    plan: str
    daily_scan_count: int
    created_at: datetime
    
    class Config:
        from_attributes = True


# Nutrition
class NutritionInfo(BaseModel):
    calories: int
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float
    sugar_g: float = 0
    sodium_mg: int = 0


class MealItem(BaseModel):
    id: Optional[str] = None
    food_class: str
    confidence: float
    estimated_grams: float
    bbox: List[int]  # [x1, y1, x2, y2]
    nutrition: NutritionInfo
    user_corrected: bool = False


class ScanResult(BaseModel):
    items: List[MealItem]
    total_nutrition: NutritionInfo
    processing_time_ms: float
    num_items: int
    model_versions: Dict[str, str]


class ScanRequest(BaseModel):
    image_base64: Optional[str] = None
    # File upload handled separately


# Meals
class MealLogCreate(BaseModel):
    meal_type: MealTypeEnum
    notes: Optional[str] = None
    items: List[MealItem]
    timestamp: datetime


class MealLogResponse(BaseModel):
    id: str
    user_id: str
    meal_type: str
    scanned_at: datetime
    image_url: Optional[str]
    notes: Optional[str]
    items: List[MealItem]
    
    class Config:
        from_attributes = True


# Analytics
class DailyNutritionResponse(BaseModel):
    date: str
    meals: List[MealLogResponse]
    totals: NutritionInfo
    targets: UserGoals
    percentage_of_target: Dict[str, float]


class WeeklyAnalyticsResponse(BaseModel):
    week_start: str
    daily_data: List[DailyNutritionResponse]
    weekly_totals: NutritionInfo
    average_nutrition: NutritionInfo


class TrendData(BaseModel):
    date: str
    calories: int
    protein_g: float
    carbs_g: float
    fat_g: float


class TrendResponse(BaseModel):
    period: str
    data: List[TrendData]
    insights: List[str]


# Feedback
class FeedbackCreate(BaseModel):
    meal_item_id: str
    original_class: str
    corrected_class: str
    original_grams: Optional[float] = None
    corrected_grams: Optional[float] = None


# Error Response
class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None
