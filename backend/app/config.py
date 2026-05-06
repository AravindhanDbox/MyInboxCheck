import os
import httpx
from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json",
}

def supabase_get(table: str, params: dict = None):
    url = f"{SUPABASE_URL}/rest/v1/{table}"
    response = httpx.get(url, headers=HEADERS, params=params or {})
    response.raise_for_status()
    return response.json()

def supabase_post(table: str, data: dict):
    url = f"{SUPABASE_URL}/rest/v1/{table}"
    headers = {
        **HEADERS,
        "Prefer": "return=representation"
    }
    response = httpx.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()