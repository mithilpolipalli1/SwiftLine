from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date

from database import get_db
from models import User, UserSubscription
from deps import get_current_user
from pydantic import BaseModel
from typing import Optional

class UpdateProfileRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    billing_address: Optional[str] = None
    correspondence_address: Optional[str] = None

router = APIRouter()

@router.get("/profile")
def get_profile(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "phone_number": current_user.phone_number,
        "email": current_user.email,
        "billing_address": current_user.billing_address,
        "correspondence_address": current_user.correspondence_address,
        "member_since": current_user.created_at.strftime("%B %Y")
    }

@router.put("/profile")
def update_profile(
    request: UpdateProfileRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if request.name is not None:
        current_user.name = request.name
    if request.email is not None:
        current_user.email = request.email
    if request.billing_address is not None:
        current_user.billing_address = request.billing_address
    if request.correspondence_address is not None:
        current_user.correspondence_address = request.correspondence_address
    db.commit()
    db.refresh(current_user)
    return {
        "success": True,
        "message": "Profile updated successfully",
        "user": {
            "name": current_user.name,
            "email": current_user.email,
            "billing_address": current_user.billing_address,
            "correspondence_address": current_user.correspondence_address,
        }
    }

@router.get("/subscription")
def get_subscription(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    sub = (
        db.query(UserSubscription)
        .filter(
            UserSubscription.user_id == current_user.id,
            UserSubscription.status == "active"
        )
        .order_by(UserSubscription.end_date.desc())
        .first()
    )
    if not sub:
        return {"has_plan": False}

    today = date.today()
    days_remaining = (sub.end_date - today).days
    days_used = (today - sub.start_date).days
    total_days = (sub.end_date - sub.start_date).days
    progress_pct = round((days_used / total_days) * 100) if total_days > 0 else 0
    plan = sub.plan

    return {
        "has_plan": True,
        "subscription": {
            "id": sub.id,
            "start_date": sub.start_date.strftime("%d %b %Y"),
            "end_date": sub.end_date.strftime("%d %b %Y"),
            "days_remaining": max(0, days_remaining),
            "days_used": days_used,
            "total_days": total_days,
            "progress_pct": min(100, progress_pct),
            "status": sub.status,
            "is_expiring_soon": 0 <= days_remaining <= 7,
            "is_expired": days_remaining < 0,
        },
        "plan": {
            "id": plan.id,
            "name": plan.name,
            "price": float(plan.price),
            "data_label": plan.data_label,
            "validity_days": plan.validity_days,
            "voice_calls": plan.voice_calls,
            "sms_count": plan.sms_count,
            "benefits": plan.benefits or [],
        }
    }
