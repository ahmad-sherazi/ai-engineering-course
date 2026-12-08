import logging
from fastapi import FastAPI
from app.core.config import APP_NAME
from app.core.log_setup import setup_logging
from app.api.routes import health, messages, students

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(title=APP_NAME)

app.include_router(health.router)
app.include_router(messages.router)
app.include_router(students.router)

logger.info("%s tayyar hai", APP_NAME)