from fastapi import FastAPI

from core.config import settings
from api.routers import auth


app = FastAPI(title=settings.APP_NAME)

app.include_router(
    auth.router,
    prefix="/api/v1"
)


@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}