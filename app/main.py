"""
#PG: This is the main file for the application. It is responsible for starting the application and importing the necessary modules.
FastAPI Application Entry Point

Initializes the application, registers routers, middleware, Websocket enpoints and lifecycle events.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.api.v1.endpoints import auth, execute, health
from app.core.config import settings
from app.db.session import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan event handler for the FastAPI application."""
    # Perform any startup tasks here (e.g., connect to databases, initialize resources)
    print("Starting up the application...")
    await init_db()
    yield
    # Perform any shutdown tasks here (e.g., close database connections, clean up resources)
    print("Shutting down the application...")