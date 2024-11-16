from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.models.models import SessionLocal, User
from app.services.action_plan_service import MockLLM
from app.services.auth_service import get_current_user

router = APIRouter()
llm = MockLLM()

class ActionPlanRequest(BaseModel):
    input_data: str

@router.post("/generate")
async def generate_action_plan(
    request: ActionPlanRequest,
    user: User = Depends(get_current_user)
):
    try:
        result = llm.generate_action_plan(request.input_data)
        return {"action_plan": result, "user": user.email}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/test-db-connection")
async def test_db_connection():
    try:
        db: Session = SessionLocal()
        user_count = db.query(User).count()
        db.close()
        return {"message": f"Connection successful, user count: {user_count}"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")
