from pydantic import BaseModel

class SendOTPRequest(BaseModel):
    phone_number: str

class VerifyOTPRequest(BaseModel):
    phone_number: str
    otp_code: str

class RechargeRequest(BaseModel):
    plan_id: int
