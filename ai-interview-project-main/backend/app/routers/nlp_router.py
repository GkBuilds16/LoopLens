from app.core.rate_limiter import limiter
from fastapi import (
    APIRouter,
    HTTPException,
     Request
)
from app.core.logger import logger
from app.services.nlp_service import (
    analyze_discussion
)
from app.schemas.predict_schema import (
    DiscussionRequest
)
# =====================================
# ROUTER
# =====================================

router = APIRouter(
    prefix="",
    tags=["NLP"]
)

# =====================================
# ANALYZE DISCUSSION
# =====================================
@router.post("/analyze-discussion")
@limiter.limit("10/minute")
def analyze(
    request: Request,
    req: DiscussionRequest
):
    try:

       result = analyze_discussion(
            req.discussion
       )

       return result

    except Exception as e:

        logger.exception(
            "NLP ERROR"
        )

        raise HTTPException(

            status_code=500,

            detail="Discussion analysis failed"
        )