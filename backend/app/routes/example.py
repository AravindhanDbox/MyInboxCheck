from fastapi import APIRouter, HTTPException
from app.config import supabase_get, supabase_post

router = APIRouter()

@router.get("/items")
def get_items():
    try:
        data = supabase_get("items")
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/items")
def create_item(name: str, description: str = ""):
    try:
        data = supabase_post("items", {
            "name": name,
            "description": description
        })
        return data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))