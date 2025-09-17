# auth/google.py
from fastapi import APIRouter, Request, HTTPException
import httpx
import json
from settings import config

router = APIRouter()

THAIBULK_APP_KEY = config.THAIBULK_APP_KEY
THAIBULK_APP_SECRET = config.THAIBULK_APP_SECRET

@router.post("/send")
async def send_otp(req: Request):
    """
    Send OTP
    """

    try:
        body = await req.body()

        data = json.loads(body)

        phone = data.get("phone")

    except Exception as e:
        raise HTTPException(status_code=400, detail="Please provide phone number")

    url = "https://otp.thaibulksms.com/v2/otp/request"

    async with httpx.AsyncClient() as client:

        response = await client.post(
            url,
            data={
                "key": THAIBULK_APP_KEY,
                "secret": THAIBULK_APP_SECRET,
                "msisdn": phone
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded"
            }
        )
        
        return response.json()
    
@router.post("/verify")
async def verify_otp(req: Request):
    """
    Verify OTP
    """

    try:
        body = await req.body()

        data = json.loads(body)

        token = data.get("token")
        pin = data.get("pin")

    except Exception as e:
        raise HTTPException(status_code=400, detail="Please provide token and pin")
    
    url = "https://otp.thaibulksms.com/v2/otp/verify"
    
    async with httpx.AsyncClient() as client:

        response = await client.post(
            url,
            data={
                "key": THAIBULK_APP_KEY,
                "secret": THAIBULK_APP_SECRET,
                "token": token,
                "pin": pin
            },
            headers={
                "accept": "application/json",
                "Content-Type": "application/x-www-form-urlencoded"
            }
        )
        
        return response.json()