from fastapi import APIRouter, Depends, HTTPException
from app.models.models import ActionPlan, Base, engine
from sqlalchemy.orm import Session

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/action-plans")
async def read_action_plans(db: Session = Depends(get_db)):
    action_plans = db.query(ActionPlan).all()
    return action_plans

@router.post("/action-plans", response_model=ActionPlan)
async def create_action_plan(action_plan: ActionPlan, db: Session = Depends(get_db)):
    db.add(action_plan)
    db.commit()
    db.refresh(action_plan)
    return action_plan
