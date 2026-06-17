from app.core.logger import logger
from fastapi import (
    APIRouter,
    HTTPException
)

from app.services.recommendation_service import (
    get_recommendations
)

# =====================================
# ROUTER
# =====================================

router = APIRouter(
    prefix="",
    tags=["Recommendations"]
)

# =====================================
# GET RECOMMENDATIONS
# =====================================

@router.get("/recommendations/{topic}")
def recommendations(topic: str):

    try:
        results = get_recommendations(
         topic
        )

        return results
    except Exception as e:

        logger.exception(
            "RECOMMENDATION ERROR"
        )
        raise HTTPException(

            status_code=500,

            detail="Recommendation failed"
        )