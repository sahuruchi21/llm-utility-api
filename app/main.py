from fastapi import FastAPI
from .routes import router   # ✅ relative import

app = FastAPI(
    title="LLM Utility API",
    description="A lightweight FastAPI service for LLM-powered utilities",
    version="1.0.0"
)

app.include_router(router)

