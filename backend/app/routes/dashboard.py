from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import get_db
from app.models.models import AwarenessActivity, ChildRecord, FoodItem, WeeklyMealPlan
from app.schemas.schemas import DashboardStatsResponse
from app.services.auth import require_worker_auth

router = APIRouter(
    prefix="/api/dashboard",
    tags=["Anganwadi Worker Dashboard"],
    dependencies=[Depends(require_worker_auth)],
)


@router.get("/stats", response_model=DashboardStatsResponse)
def get_dashboard_stats(db: Session = Depends(get_db)):
    """Retrieve summary statistics for the Anganwadi worker dashboard (demo data clearly marked)."""
    total_children = db.query(ChildRecord).filter(ChildRecord.is_demo.is_(False)).count()
    total_activities = db.query(AwarenessActivity).count()
    completed_activities = db.query(AwarenessActivity).filter(AwarenessActivity.is_completed.is_(True)).count()
    available_foods = db.query(FoodItem).count()
    total_meals = db.query(WeeklyMealPlan).count()

    return DashboardStatsResponse(
        is_demo_data=True,
        notice=(
            "Food, meal, and activity totals include seeded demonstration content. "
            "Child totals reflect records registered by an authenticated worker; no child samples are preloaded. "
            "Not medical advice."
        ),
        total_registered_children=total_children,
        total_nutrition_activities=total_activities,
        completed_activities=completed_activities,
        available_food_items=available_foods,
        total_meal_plans=total_meals,
        parent_awareness_reach_percent=None,
    )
