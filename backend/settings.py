from pydantic import BaseSettings
from typing import Optional

class Config(BaseSettings):

    # Google
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    GOOGLE_REDIRECT_URI: str

    # Facebook
    FACEBOOK_CLIENT_ID: str
    FACEBOOK_CLIENT_SECRET: str
    FACEBOOK_REDIRECT_URI: str

    # Line
    LINE_CLIENT_ID: str
    LINE_CLIENT_SECRET: str
    LINE_REDIRECT_URI: str

    # OTP
    THAIBULK_APP_KEY: str
    THAIBULK_APP_SECRET: str

    class Config:
        env_file = '.env'
        env_file_encoding = 'utf-8'


config = Config()