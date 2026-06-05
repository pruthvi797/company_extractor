import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from config.settings import APP_NAME, APP_VERSION
from backend.database.db import init_db
from backend.routes.extract import router as extract_router
from backend.routes.history import router as history_router

app = FastAPI(title=APP_NAME, version=APP_VERSION)

# Allow Streamlit frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB tables on startup
@app.on_event("startup")
def startup():
    init_db()

# Register routers
app.include_router(extract_router, prefix="/api")
app.include_router(history_router, prefix="/api")


@app.get("/")
def root():
    return {"app": APP_NAME, "version": APP_VERSION, "status": "running"}


@app.get("/health")
def health():
    return {"status": "ok"}
