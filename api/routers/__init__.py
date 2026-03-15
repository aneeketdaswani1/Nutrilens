"""
API routers for NutriLens
"""
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List
import logging

from api.database import get_db
from api.schemas import (
    ScanResult, MealLogResponse, MealLogCreate, DailyNutritionResponse,
    WeeklyAnalyticsResponse, TrendResponse, UserResponse, UserGoals
)
from api.models import User, MealLog, MealItem, UserGoals as UserGoalsModel
from api.services.model_service import get_model_service
from PIL import Image
import io

logger = logging.getLogger(__name__)

# Create routers
scan_router = APIRouter(prefix="/api/v1/scan", tags=["scanning"])
meals_router = APIRouter(prefix="/api/v1/meals", tags=["meals"])
analytics_router = APIRouter(prefix="/api/v1/analytics", tags=["analytics"])
user_router = APIRouter(prefix="/api/v1/user", tags=["user"])


# Scanning endpoints
@scan_router.post("")
async def scan_food(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = None  # Would be dependency for auth
):
    """
    POST /api/v1/scan
    Scan food image and return nutrition breakdown
    """
    try:
        # Read image
        contents = await file.read()
        image = Image.open(io.BytesIO(contents))
        
        # Run inference
        model_service = get_model_service()
        result = await model_service.predict(image)
        
        if result.get('error'):
            raise HTTPException(status_code=400, detail=result['error'])
        
        return result
    
    except Exception as e:
        logger.error(f"Scan error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@scan_router.get("/health")
async def scan_health():
    """Health check for model service"""
    model_service = get_model_service()
    return model_service.health_check()


# Meal logging endpoints
@meals_router.post("")
def create_meal(
    meal: MealLogCreate,
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    POST /api/v1/meals
    Save a scanned meal to user's log
    """
    try:
        # In real implementation, get user from auth token
        user_id = "user_123"  # Placeholder
        
        # Create meal log
        meal_log = MealLog(
            user_id=user_id,
            meal_type=meal.meal_type.value,
            notes=meal.notes,
            scanned_at=meal.timestamp
        )
        db.add(meal_log)
        db.commit()
        db.refresh(meal_log)
        
        # Create meal items
        for item in meal.items:
            meal_item = MealItem(
                meal_id=meal_log.id,
                food_class=item.food_class,
                confidence=item.confidence,
                estimated_grams=item.estimated_grams,
                calories=item.nutrition.calories,
                protein_g=item.nutrition.protein_g,
                carbs_g=item.nutrition.carbs_g,
                fat_g=item.nutrition.fat_g,
                fiber_g=item.nutrition.fiber_g,
                sugar_g=item.nutrition.sugar_g,
                sodium_mg=item.nutrition.sodium_mg,
                bbox_x1=item.bbox[0],
                bbox_y1=item.bbox[1],
                bbox_x2=item.bbox[2],
                bbox_y2=item.bbox[3]
            )
            db.add(meal_item)
        
        db.commit()
        
        return {"id": meal_log.id, "status": "created"}
    
    except Exception as e:
        db.rollback()
        logger.error(f"Meal creation error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@meals_router.get("")
def get_meals(
    date_from: datetime = Query(None),
    date_to: datetime = Query(None),
    limit: int = Query(20),
    offset: int = Query(0),
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    GET /api/v1/meals?date_from=&date_to=&limit=&offset=
    Get meal history with pagination and date filtering
    """
    user_id = "user_123"  # Placeholder
    
    query = db.query(MealLog).filter(MealLog.user_id == user_id)
    
    if date_from:
        query = query.filter(MealLog.scanned_at >= date_from)
    if date_to:
        query = query.filter(MealLog.scanned_at <= date_to)
    
    total = query.count()
    meals = query.order_by(MealLog.scanned_at.desc()).offset(offset).limit(limit).all()
    
    return {
        "total": total,
        "limit": limit,
        "offset": offset,
        "meals": meals
    }


@meals_router.delete("/{meal_id}")
def delete_meal(
    meal_id: str,
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    DELETE /api/v1/meals/{id}
    Delete meal
    """
    meal = db.query(MealLog).filter(MealLog.id == meal_id).first()
    if not meal:
        raise HTTPException(status_code=404, detail="Meal not found")
    
    db.delete(meal)
    db.commit()
    
    return {"status": "deleted"}


# Analytics endpoints
@analytics_router.get("/daily")
def get_daily_analytics(
    date: str = Query(...),
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    GET /api/v1/analytics/daily?date=
    Returns daily totals: calories, protein, carbs, fat, fiber
    """
    user_id = "user_123"  # Placeholder
    
    # Parse date
    target_date = datetime.strptime(date, "%Y-%m-%d")
    next_date = target_date + timedelta(days=1)
    
    # Get meals for day
    meals = db.query(MealLog).filter(
        MealLog.user_id == user_id,
        MealLog.scanned_at >= target_date,
        MealLog.scanned_at < next_date
    ).all()
    
    # Calculate totals
    totals = {
        'calories': 0,
        'protein_g': 0,
        'carbs_g': 0,
        'fat_g': 0,
        'fiber_g': 0,
        'sugar_g': 0,
        'sodium_mg': 0
    }
    
    for meal in meals:
        for item in meal.items:
            totals['calories'] += item.calories
            totals['protein_g'] += item.protein_g
            totals['carbs_g'] += item.carbs_g
            totals['fat_g'] += item.fat_g
            totals['fiber_g'] += item.fiber_g
            totals['sugar_g'] += item.sugar_g
            totals['sodium_mg'] += item.sodium_mg
    
    return {
        "date": date,
        "meals": len(meals),
        "totals": totals
    }


@analytics_router.get("/weekly")
def get_weekly_analytics(
    week_start: str = Query(...),
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    GET /api/v1/analytics/weekly?week_start=
    Returns 7-day aggregated nutrition data
    """
    user_id = "user_123"  # Placeholder
    
    start_date = datetime.strptime(week_start, "%Y-%m-%d")
    end_date = start_date + timedelta(days=7)
    
    meals = db.query(MealLog).filter(
        MealLog.user_id == user_id,
        MealLog.scanned_at >= start_date,
        MealLog.scanned_at < end_date
    ).all()
    
    return {
        "week_start": week_start,
        "num_meals": len(meals),
        "days_tracked": len(set(m.scanned_at.date() for m in meals))
    }


@analytics_router.get("/trends")
def get_trends(
    period: str = Query("30d"),
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    GET /api/v1/analytics/trends?period=30d
    Returns trend data for charts
    """
    return {
        "period": period,
        "insights": [
            "High protein intake this week",
            "Consistent meal logging",
            "Average daily calories: 2150"
        ]
    }


# User endpoints
@user_router.get("/goals")
def get_user_goals(
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    GET /api/v1/user/goals
    Get nutrition targets
    """
    user_id = "user_123"  # Placeholder
    
    goals = db.query(UserGoalsModel).filter(
        UserGoalsModel.user_id == user_id
    ).first()
    
    if not goals:
        return {
            "calories_target": 2100,
            "protein_target": 150,
            "carbs_target": 250,
            "fat_target": 70
        }
    
    return goals


@user_router.put("/goals")
def update_user_goals(
    goals: UserGoals,
    db: Session = Depends(get_db),
    current_user: User = None
):
    """
    PUT /api/v1/user/goals
    Update nutrition targets
    """
    user_id = "user_123"  # Placeholder
    
    user_goals = db.query(UserGoalsModel).filter(
        UserGoalsModel.user_id == user_id
    ).first()
    
    if not user_goals:
        user_goals = UserGoalsModel(user_id=user_id)
        db.add(user_goals)
    
    user_goals.calories_target = goals.calories_target
    user_goals.protein_target = goals.protein_target
    user_goals.carbs_target = goals.carbs_target
    user_goals.fat_target = goals.fat_target
    
    db.commit()
    
    return {"status": "updated"}
