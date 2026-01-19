from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os

from .routers import (
    auth,
    users,
    appointments,
    vitals,
    communities,
    inquiries,
    reviews,
    uploads,
)

app = FastAPI(title="ElderConnect API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")
UPLOAD_DIR = os.path.join(STATIC_DIR, "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(appointments.router)
app.include_router(vitals.router)
app.include_router(communities.router)
app.include_router(inquiries.router)
app.include_router(reviews.router)
app.include_router(uploads.router)


@app.get("/")
async def root():
    return {"message": "Welcome to ElderConnect API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
