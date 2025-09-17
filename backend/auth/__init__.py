# auth/__init__.py
from fastapi import APIRouter

from auth import google
from auth import facebook
from auth import line
from auth import otp

router = APIRouter()

router.include_router(google.router, prefix="/google", tags=["auth"])
router.include_router(facebook.router, prefix="/facebook", tags=["auth"])
router.include_router(line.router, prefix="/line", tags=["auth"])
router.include_router(otp.router, prefix="/otp", tags=["auth"])