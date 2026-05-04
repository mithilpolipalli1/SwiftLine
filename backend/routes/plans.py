from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date, timedelta

from database import get_db
from models import User, DataPlan, UserSubscription
from schemas import RechargeRequest
from deps import get_current_user

router = APIRouter()

@router.get("")
def get_plans(db: Session = Depends(get_db)):
    plans = db.query(DataPlan).filter(DataPlan.is_active == True).all()
    return [
        {
            "id": p.id,
            "name": p.name,
            "price": float(p.price),
            "data_label": p.data_label,
            "validity_days": p.validity_days,
            "voice_calls": p.voice_calls,
            "sms_count": p.sms_count,
            "benefits": p.benefits or [],
            "is_popular": p.is_popular,
        }
        for p in plans
    ]

@router.post("/recharge")
def recharge(
    request: RechargeRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    plan = db.query(DataPlan).filter(
        DataPlan.id == request.plan_id,
        DataPlan.is_active == True
    ).first()
    if not plan:
        raise HTTPException(status_code=404, detail="Plan not found")

    db.query(UserSubscription).filter(
        UserSubscription.user_id == current_user.id,
        UserSubscription.status == "active"
    ).update({"status": "expired"})
    db.commit()

    start = date.today()
    end = start + timedelta(days=plan.validity_days)
    sub = UserSubscription(
        user_id=current_user.id,
        plan_id=plan.id,
        start_date=start,
        end_date=end,
        status="active"
    )
    db.add(sub)
    db.commit()
    db.refresh(sub)

    return {
        "success": True,
        "message": f"Recharged with {plan.name} successfully",
        "subscription": {
            "id": sub.id,
            "plan_name": plan.name,
            "start_date": sub.start_date.strftime("%d %b %Y"),
            "end_date": sub.end_date.strftime("%d %b %Y"),
            "days_remaining": plan.validity_days,
        }
    }
