from fastapi import APIRouter, Request, HTTPException, Depends, Response
from fastapi.responses import RedirectResponse
import httpx
from urllib.parse import urlencode
from settings import config

router = APIRouter()

FACEBOOK_CLIENT_ID = config.FACEBOOK_CLIENT_ID
FACEBOOK_CLIENT_SECRET = config.FACEBOOK_CLIENT_SECRET
FACEBOOK_REDIRECT_URI = config.FACEBOOK_REDIRECT_URI

FACEBOOK_AUTH_URL = "https://www.facebook.com/v23.0/dialog/oauth"
FACEBOOK_TOKEN_URL = "https://graph.facebook.com/v23.0/oauth/access_token"
FACEBOOK_PROFILE_URL = "https://graph.facebook.com/v23.0/me"

@router.get("/login")
async def facebook_login():
    """
    Redirect user to Facebook login page
    """

    params = {
        "client_id": FACEBOOK_CLIENT_ID,
        "redirect_uri": FACEBOOK_REDIRECT_URI,
        "state": "deverhood",
        "scope": "email,public_profile",
        "response_type": "code"
    }
    
    url = f"{FACEBOOK_AUTH_URL}?{urlencode(params)}"

    return RedirectResponse(url=url)

async def get_access_token(code: str):
    """
    Exchange authorization code for access token
    """
    
    async with httpx.AsyncClient() as client:

        params = {
            "client_id": FACEBOOK_CLIENT_ID,
            "client_secret": FACEBOOK_CLIENT_SECRET,
            "redirect_uri": FACEBOOK_REDIRECT_URI,
            "code": code
        }

        url = f"{FACEBOOK_TOKEN_URL}?{urlencode(params)}"
        
        token_res = await client.get(url)

        if token_res.status_code != 200:
            raise HTTPException(status_code=400, detail=f"Token exchange failed: {token_res.text}")

        token_data = token_res.json()
        access_token = token_data.get("access_token")

        if not access_token:
            raise HTTPException(status_code=400, detail="No ID token received")
        
        return access_token
    
async def get_user_info(access_token: str):
    """
    Decode and Verify id_token for user info
    """

    async with httpx.AsyncClient() as client:

        params = {
            "access_token": access_token,
            "fields": "id,name,email,picture.type(large)"
        }

        url = f"{FACEBOOK_PROFILE_URL}?{urlencode(params)}"

        profile_res = await client.get(url)

        if profile_res.status_code != 200:
            raise HTTPException(status_code=400, detail=f"Failed to get profile")

        user_info = profile_res.json()

        return user_info

@router.get("/callback")
async def facebook_callback(request: Request, response: Response):
    """
    Callback api for Facebook
    """

    code = request.query_params.get("code")
    
    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")
    
    access_token = await get_access_token(code)

    user_info = await get_user_info(access_token)

    return user_info