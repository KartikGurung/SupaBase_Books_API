import time
from fastapi import FastAPI, Request
from routers.book_routes import router as book_routes
from routers.auth_routes import router as auth_routes


# Book / User FastApi
app = FastAPI(
    title="SupaBase Book API",
    description="Supabase Book API with FastAPI",
    version="1.0.0"
)

app.include_router(book_routes)
app.include_router(auth_routes)


@app.middleware('http')
async def request_matrix(request: Request, call_next):

    # Time starts once request is recieved
    start_time = time.perf_counter()

    # We are calling API and waiting untill its response
    response = await call_next(request)

    # Check process time by getting current time and check difference with start time.
    process_time = time.perf_counter()-start_time

    response.headers["X-Process-Time"] = f"{process_time:.4f}"

    print(request.method, request.url.path,
          response.status_code, f"{process_time:.4f}")
    return response


@app.get('/', tags=["Root"])
def home():
    return {
        "message": "Supabase API is running"
    }
