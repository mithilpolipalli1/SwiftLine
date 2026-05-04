from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta, date
import random, string, os

from database import get_db
from models import User, OTPSession, Session as SessionModel, UserSubscription, DataPlan
from schemas import SendOTPRequest, VerifyOTPRequest
from deps import get_current_user

router = APIRouter()

OTP_EXPIRE_MINUTES = int(os.getenv("OTP_EXPIRE_MINUTES", 5))
SESSION_EXPIRE_DAYS = int(os.getenv("SESSION_EXPIRE_DAYS", 7))

# ── Indian name pool ──────────────────────────────────────────
FIRST_NAMES = [
    "Aarav", "Arjun", "Amit", "Aditya", "Akash", "Ankit", "Ashok",
    "Deepak", "Dev", "Farhan", "Gaurav", "Harsh", "Ishan", "Karan",
    "Kunal", "Manoj", "Mohit", "Nikhil", "Pranav", "Rahul", "Raj",
    "Rajesh", "Ravi", "Rohit", "Rohan", "Sahil", "Sameer", "Sanjay",
    "Shubham", "Suresh", "Tarun", "Uday", "Vikram", "Vikas", "Vishal",
    "Anjali", "Ananya", "Bhavna", "Deepika", "Divya", "Garima",
    "Isha", "Kavya", "Komal", "Meera", "Neha", "Nisha", "Pooja",
    "Priya", "Riya", "Shreya", "Simran", "Sneha", "Sonal", "Swati",
    "Tanvi", "Tara", "Usha", "Vandana", "Varsha"
]

LAST_NAMES = [
    "Sharma", "Verma", "Gupta", "Singh", "Kumar", "Patel", "Shah",
    "Mehta", "Joshi", "Nair", "Reddy", "Rao", "Iyer", "Pillai",
    "Menon", "Bose", "Das", "Dubey", "Tiwari", "Saxena", "Pandey",
    "Mishra", "Kapoor", "Malhotra", "Chopra", "Sinha", "Jain",
    "Aggarwal", "Bansal", "Choudhary", "Desai", "Gandhi", "Hegde",
    "Kulkarni", "Lal", "Murthy", "Naidu", "Oberoi", "Patil", "Qureshi"
]

def _generate_name(phone: str) -> str:
    seed = sum(int(d) for d in phone if d.isdigit())
    rng = random.Random(seed)
    return f"{rng.choice(FIRST_NAMES)} {rng.choice(LAST_NAMES)}"

def _generate_email(name: str) -> str:
    return name.lower().replace(" ", ".") + "@gmail.com"

def _generate_address(phone: str) -> str:
    flat_options = [101,202,303,404,505,606,707,808,909,1001]
    buildings = ["Sai Residency","Green Valley Apartments","Royal Enclave",
        "Magnolia Classic","Sri Sai Towers","Lakshmi Nilayam","Paradise Residency",
        "Sunshine Apartments","Sri Venkata Towers","Golden Heights"]
    areas = ["Madhapur","Gachibowli","Kukatpally","Miyapur","Kondapur",
        "Hitech City","Begumpet","Ameerpet","SR Nagar","Dilsukhnagar"]
    cities = ["Hyderabad,Telangana,500081","Hyderabad,Telangana,500049",
        "Hyderabad,Telangana,500072","Hyderabad,Telangana,500018"]
    seed = sum(int(d) for d in phone if d.isdigit())
    flat = flat_options[seed % len(flat_options)]
    building = buildings[seed % len(buildings)]
    area = areas[(seed * 3) % len(areas)]
    city = cities[(seed * 7) % len(cities)]
    return f"Flat No {flat}, {building}, {area}, {city}"

# ─────────────────────────────────────────────────────────────

def _generate_otp(length=6):
    return "".join(random.choices(string.digits, k=length))

def _generate_token(length=64):
    return "".join(random.choices(string.ascii_letters + string.digits, k=length))

def _auto_assign_plan(user: User, db: Session):
    existing = db.query(UserSubscription).filter(
        UserSubscription.user_id == user.id
    ).first()
    if existing:
        return

    seed = sum(int(d) for d in user.phone_number if d.isdigit())
    rng = random.Random(seed)
    roll = rng.randint(1, 100)

    if roll <= 10:
        return

    plan_id = rng.choices(
        [1,   2,   3,   4,   5],
        weights=[20, 25, 30, 15, 10],
        k=1
    )[0]

    plan = db.query(DataPlan).filter(
        DataPlan.id == plan_id,
        DataPlan.is_active == True
    ).first()
    if not plan:
        return

    today = date.today()
    if roll <= 30:
        days_after_end = rng.randint(1, 20)
        end_date = today - timedelta(days=days_after_end)
        start_date = end_date - timedelta(days=plan.validity_days)
        status = "expired"
    else:
        days_used = rng.randint(1, plan.validity_days - 1)
        start_date = today - timedelta(days=days_used)
        end_date = start_date + timedelta(days=plan.validity_days)
        status = "active"

    sub = UserSubscription(
        user_id=user.id,
        plan_id=plan.id,
        start_date=start_date,
        end_date=end_date,
        status=status
    )
    db.add(sub)
    db.commit()


@router.post("/send-otp")
def send_otp(request: SendOTPRequest, db: Session = Depends(get_db)):
    phone = request.phone_number
    user = db.query(User).filter(User.phone_number == phone).first()
    if not user:
        generated_name = _generate_name(phone)
        generated_email = _generate_email(generated_name)
        user = User(phone_number=phone, name=generated_name, email=generated_email)
        db.add(user)
        db.commit()
        db.refresh(user)
    db.query(OTPSession).filter(
        OTPSession.phone_number == phone,
        OTPSession.is_used == False
    ).update({"is_used": True})
    db.commit()
    otp_code = _generate_otp()
    otp_session = OTPSession(
        phone_number=phone,
        otp_code=otp_code,
        expires_at=datetime.utcnow() + timedelta(minutes=OTP_EXPIRE_MINUTES)
    )
    db.add(otp_session)
    db.commit()
    return {
        "success": True,
        "message": f"OTP sent to +91 {phone}",
        "dev_otp": otp_code,
        "expires_in_seconds": OTP_EXPIRE_MINUTES * 60,
        "is_new_user": True
    }


@router.post("/verify-otp")
def verify_otp(request: VerifyOTPRequest, db: Session = Depends(get_db)):
    otp_record = (
        db.query(OTPSession)
        .filter(
            OTPSession.phone_number == request.phone_number,
            OTPSession.otp_code == request.otp_code,
            OTPSession.is_used == False,
            OTPSession.expires_at > datetime.utcnow()
        )
        .order_by(OTPSession.created_at.desc())
        .first()
    )
    if not otp_record:
        raise HTTPException(status_code=400, detail="Invalid or expired OTP. Please try again.")
    otp_record.is_used = True
    db.commit()

    user = db.query(User).filter(User.phone_number == request.phone_number).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Auto assign plan if no history
    _auto_assign_plan(user, db)

    # Save address to DB if not already set
    if not user.billing_address:
        addr = _generate_address(user.phone_number)
        user.billing_address = addr
        user.correspondence_address = addr
        db.commit()

    token = _generate_token()
    session = SessionModel(
        session_token=token,
        user_id=user.id,
        expires_at=datetime.utcnow() + timedelta(days=SESSION_EXPIRE_DAYS)
    )
    db.add(session)
    db.commit()
    return {
        "success": True,
        "session_token": token,
        "user": {
            "id": user.id,
            "name": user.name,
            "phone_number": user.phone_number,
            "email": user.email,
        }
    }


@router.post("/logout")
def logout(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    db.query(SessionModel).filter(SessionModel.user_id == current_user.id).delete()
    db.commit()
    return {"success": True, "message": "Logged out successfully"}


@router.get("/me")
def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "phone_number": current_user.phone_number,
        "email": current_user.email,
    }