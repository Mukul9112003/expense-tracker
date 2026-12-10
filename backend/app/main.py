from fastapi import FastAPI

from app.core.config import settings
from app.api.routers import auth
from app.api.routers import categories

app = FastAPI(title=settings.APP_NAME)

app.include_router(auth.router,prefix="/api/v1")
app.include_router(categories.router,prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}