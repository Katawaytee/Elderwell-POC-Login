from fastapi import APIRouter, Request, HTTPException, Response
from fastapi.responses import RedirectResponse
import httpx
from urllib.parse import quote
from google.oauth2 import id_token
from google.auth.transport import requests
from settings import config

router = APIRouter()

GOOGLE_CLIENT_ID = config.GOOGLE_CLIENT_ID
GOOGLE_CLIENT_SECRET = config.GOOGLE_CLIENT_SECRET
GOOGLE_REDIRECT_URI = config.GOOGLE_REDIRECT_URI

GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"

@router.get("/login")
async def google_login():
    """
    Redirect user to Google login page
    """

    encoded_redirect_uri = quote(GOOGLE_REDIRECT_URI, safe='')
    scope = "openid email profile"

    url = (
        f"{GOOGLE_AUTH_URL}?"
        f"scope={quote(scope)}&"
        f"access_type=offline&"
        f"include_granted_scopes=true&"
        f"response_type=code&"
        f"state=deverhood&"
        f"redirect_uri={encoded_redirect_uri}&"
        f"client_id={GOOGLE_CLIENT_ID}"
    )

    return RedirectResponse(url=url)

async def get_id_token(code: str):
    """
    Exchange authorization code for ID token
    """

    async with httpx.AsyncClient() as client:
        
        token_res = await client.post(
            GOOGLE_TOKEN_URL,
            data={
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": GOOGLE_REDIRECT_URI,
                "client_id": GOOGLE_CLIENT_ID,
                "client_secret": GOOGLE_CLIENT_SECRET,
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

        if token_res.status_code != 200:
            raise HTTPException(status_code=400, detail=f"Token exchange failed: {token_res.text}")

        token_data = token_res.json()
        token = token_data.get("id_token")

        if not token:
            raise HTTPException(status_code=400, detail="No ID token received")

        return token

@router.get("/callback")
async def google_callback(request: Request, response: Response):
    """
    Callback api for Google
    """

    code = request.query_params.get("code")

    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")
    
    token = await get_id_token(code)

    try:
        user_info = id_token.verify_oauth2_token(
            token,
            requests.Request(),
            GOOGLE_CLIENT_ID,
            clock_skew_in_seconds=10
        )
        
        return user_info

    except Exception as e:
        raise HTTPException(
            status_code=401,
            detail=f"Invalid or expired Google token: {str(e)}"
        )
