from pydantic import BaseModel
from typing import Optional

class FacebookUser(BaseModel):
    id: str
    name: Optional[str] = None
    email: str = None
    picture: Optional[str] = None