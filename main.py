from fastapi import FastAPI
from database import supabase
from routers.book_routers import router as book_routers

app = FastAPI(
    title="SupaBase Book API",
    description= "Supabase Book API with FastAPI",
    version="1.0.0"
)

app.include_router(book_routers)

@app.get('/', tags=["Root"])
def home():
    return {
        "message" : "Supabase API is running"
    }

