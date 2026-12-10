from fastapi import FastAPI

from app.core.config import settings
from app.api.routers import auth
from app.api.routers import categories
from app.api.routers import expenses
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(title=settings.APP_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router,prefix="/api/v1")
app.include_router(categories.router,prefix="/api/v1")
app.include_router(expenses.router, prefix="/api/v1")
@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}