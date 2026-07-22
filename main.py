from fastapi import FastAPI
from routers.book_routes import router as book_routes
from routers.auth_routes import router as auth_routes

# Book / User FastApi
app = FastAPI(
    title="SupaBase Book API",
    description= "Supabase Book API with FastAPI",
    version="1.0.0"
)

app.include_router(book_routes)
app.include_router(auth_routes)

@app.get('/', tags=["Root"])
def home():
    return {
        "message" : "Supabase API is running"
    }

