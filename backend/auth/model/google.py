# auth/model/google.py
from pydantic import BaseModel
from typing import Optional

class GoogleUserResponse(BaseModel):
    id: str
    email: str
    name: Optional[str] = None
    picture: Optional[str] = None