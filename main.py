from fastapi import FastAPI
from routers.book_routers import router as book_routers
from routers.auth_routers import router as auth_routers

# Book / User FastApi
app = FastAPI(
    title="SupaBase Book API",
    description= "Supabase Book API with FastAPI",
    version="1.0.0"
)

app.include_router(book_routers)
app.include_router(auth_routers)

@app.get('/', tags=["Root"])
def home():
    return {
        "message" : "Supabase API is running"
    }

