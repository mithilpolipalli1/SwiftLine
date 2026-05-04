from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from database import get_db
from models import Session as SessionModel, User

def get_current_user(
    authorization: str = Header(default=None),
    db: Session = Depends(get_db)
) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authentication required. Please login.")
    token = authorization.split(" ", 1)[1]
    session = (
        db.query(SessionModel)
        .filter(
            SessionModel.session_token == token,
            SessionModel.expires_at > datetime.utcnow()
        )
        .first()
    )
    if not session:
        raise HTTPException(status_code=401, detail="Session expired. Please login again.")
    return session.user
