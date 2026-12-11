import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")
BASE_URL = "https://www.saucedemo.com/"
BROWSER = os.getenv("BROWSER",'chrome').lower()
HEADLESS = os.getenv("HEADLESS","false").lower()=='true'
EXPLICIT_WAIT = 10

def get_credentails():
    username = os.getenv("SAUCE_USERNAME")
    password = os.getenv('SAUCE_PASSWORD')
    if not username or not password:
        raise ValueError("SauceDemo credentials are missing")
    return username,password