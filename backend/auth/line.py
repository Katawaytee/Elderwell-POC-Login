from fastapi import APIRouter, Request, HTTPException, Response, Depends
from fastapi.responses import RedirectResponse
from settings import config
import httpx

router = APIRouter()

LINE_CLIENT_ID = config.LINE_CLIENT_ID
LINE_CLIENT_SECRET = config.LINE_CLIENT_SECRET
LINE_REDIRECT_URI = config.LINE_REDIRECT_URI

LINE_AUTH_URL = "https://access.line.me/oauth2/v2.1/authorize"
LINE_TOKEN_URL = "https://api.line.me/oauth2/v2.1/token"
LINE_VERIFY_URL = "https://api.line.me/oauth2/v2.1/verify"

@router.get("/login")
async def line_login():
    """
    Redirect user to LINE's authorization page.
    """

    params = {
        "response_type": "code",
        "client_id": LINE_CLIENT_ID,
        "redirect_uri": LINE_REDIRECT_URI,
        "scope": "profile%20openid%20email",
        "state": "random_state_123",
        "response_mode": "query",
    }
    
    url = f"{LINE_AUTH_URL}?" + "&".join([f"{k}={v}" for k, v in params.items()])

    return RedirectResponse(url=url)

async def get_id_token(code: str):
    """
    Exchange authorization code for id token
    """
    
    async with httpx.AsyncClient() as client:

        token_res = await client.post(
            LINE_TOKEN_URL,
            data={
                "grant_type": "authorization_code",
                "code": code,
                "redirect_uri": LINE_REDIRECT_URI,
                "client_id": LINE_CLIENT_ID,
                "client_secret": LINE_CLIENT_SECRET,
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )

        if token_res.status_code != 200:
            raise HTTPException(status_code=400, detail=f"Token exchange failed: {token_res.text}")

        token_data = token_res.json()
        id_token = token_data.get("id_token")

        if not id_token:
            raise HTTPException(status_code=400, detail="No ID token received")
        
        return id_token

async def get_user_info(id_token: str):
    """
    Decode and Verify id_token for user info
    """

    async with httpx.AsyncClient() as client:

        user_res = await client.post(
            LINE_VERIFY_URL,
            data={
                "id_token": id_token,
                "client_id": LINE_CLIENT_ID
            },
            headers={"Content-Type": "application/x-www-form-urlencoded"},
        )

        if user_res.status_code != 200:
            raise HTTPException(status_code=400, detail=f"Failed to get user info code: {id_token}")

        user_info = user_res.json()

        return user_info

@router.get("/callback")
async def line_callback(request: Request, response: Response):
    """
    Callback api for Line
    """

    code = request.query_params.get("code")

    if not code:
        raise HTTPException(status_code=400, detail="Missing authorization code")

    
    id_token = await get_id_token(code)

    user_info = await get_user_info(id_token)

    return user_info