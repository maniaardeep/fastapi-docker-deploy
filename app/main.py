from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
from datetime import datetime, timezone
from contextlib import asynccontextmanager
import logging

from app.database import Base, engine
from app.routers import users


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting FastAPI application")

    Base.metadata.create_all(bind=engine)

    yield

    logger.info("Shutting down FastAPI application")


app = FastAPI(
    title="My FastAPI Application",
    description="FastAPI Docker CI/CD Demo",
    version="1.0.0",
    root_path="/gitaction",
    #root_path_in_servers=False
)




app.include_router(users.router)


@app.get("/")
def home():

    return {
        "message": "Welcome to User Management API",
        "status": "success",
        "version": "1.0.0"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/api/version")
def version():

    return {
        "version": app.version,
        "deployment": "Docker + GitHub Actions"
    }


@app.exception_handler(Exception)
async def global_exception_handler(
    request: Request,
    exc: Exception
):

    logger.exception("Unhandled application error")

    return JSONResponse(
        status_code=500,
        content={
            "message": "Internal server error"
        }
    )