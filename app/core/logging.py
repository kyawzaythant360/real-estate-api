import logging
from app.core.config import settings


def get_logger(name: str):
    logger = logging.getLogger(name)
    level = getattr(logging, settings.LOGGING_LEVEL, logging.INFO)
    logger.setLevel(level)
    return logger
