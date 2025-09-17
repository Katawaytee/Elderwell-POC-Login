# auth/model/google.py
from pydantic import BaseModel
from typing import Optional

class OTPRequest(BaseModel):
    phone: str