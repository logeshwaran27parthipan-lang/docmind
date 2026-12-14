from fastapi import FastAPI

from app.api.routes import auth, documents
from app.core.config import settings

app = FastAPI(title=settings.app_name)

app.include_router(auth.router)
app.include_router(documents.router)



@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.environment}