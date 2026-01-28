from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from .database.database import engine, Base
from .models import user, appointment, vital, community, inquiry, review
import logging
import traceback

# Setup logging
logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

# Create tables
Base.metadata.create_all(bind=engine)

from .routers import (
    auth,
    users,
    appointments,
    vitals,
    communities,
    inquiries,
    reviews,
)

app = FastAPI(title="ElderConnect API", debug=True)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Global exception: {exc}\n{traceback.format_exc()}")
    return JSONResponse(
        status_code=500,
        content={"message": "Internal Server Error", "detail": str(exc), "trace": traceback.format_exc()},
    )

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(appointments.router)
app.include_router(vitals.router)
app.include_router(communities.router)
app.include_router(inquiries.router)
app.include_router(reviews.router)


@app.get("/")
async def root():
    return {"message": "Welcome to ElderConnect API"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
