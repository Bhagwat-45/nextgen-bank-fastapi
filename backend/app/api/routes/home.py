from fastapi import APIRouter
from ...core.logging import get_logger

logger = get_logger()
router = APIRouter(prefix="/home")

@router.get("/")
def home():
    logger.info("Home Page Accessed")
    logger.debug("Home Page Debug")
    logger.error("home page gone")
    logger.warning("WARAM")
    logger.critical("SLDL")
    return {
        "message" : "Welcome to the API"
    }