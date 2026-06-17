from app.core.logger import logger
from app.core.rate_limiter import limiter
from fastapi import (
    APIRouter,
    HTTPException,
    Request
)
from app.ml.engine import loader
from app.ml.engine.insights import (
    get_topic_insights
)
from app.schemas.response_schema import (
    PredictionResponse
)
from app.services.ml_service import (
    generate_predictions,
    generate_topic_probabilities,
    calculate_probability,
    get_model_metrics
)
# =====================================
# SCHEMAS
# =====================================

from app.schemas.predict_schema import (

    PredictRequest,

    ProbabilityRequest
)

# =====================================
# SERVICES
# =====================================

# =====================================
# ROUTER
# =====================================

router = APIRouter(

    prefix="",

    tags=["Prediction"]
)

# =====================================
# PREDICT ROUTE
# =====================================
@router.post(
    "/predict",
    response_model=PredictionResponse
)
@limiter.limit("20/minute")
def predict(
    request: Request,
    req: PredictRequest
):

    try:

        role = req.role.lower()

        level = req.level.lower()

       
        # =================================
        # ML PREDICTIONS
        # =================================

        predictions = (

            generate_predictions(

                role=role,

                level=level
            )
        )
        insights = get_topic_insights(

            role,

            level
        )
        # =================================
        # COMPANY ANALYSIS
        # =================================

        
        return {

            "predictions":
            predictions,

            "topic_insights":
            insights
        }

    except Exception as e:

        logger.exception(
            "PREDICT ERROR"
        )

        raise HTTPException(

            status_code=500,

            detail="Prediction failed"
        )

# =====================================
# ALL TOPIC PROBABILITIES
# =====================================
@router.post("/topic-probabilities")
@limiter.limit("20/minute")
def topic_probabilities(

    request: Request,

    req: PredictRequest
):
    try:

        role = req.role.lower()

        level = req.level.lower()

        results = (

            generate_topic_probabilities(

                role=role,

                level=level
            )
        )

        return {

            "topics": results
        }

    except Exception as e:

        logger.exception(
    "TOPIC PROBABILITY ERROR"
)

        raise HTTPException(

            status_code=500,

            detail=(
                "Topic probability "
                "generation failed"
            )
        )
# =====================================
# MODEL METRICS
# =====================================

@router.get("/metrics")
def metrics():

    try:

        return get_model_metrics()

    except Exception as e:

        logger.exception(
            "METRICS ERROR"
        )

        raise HTTPException(

            status_code=500,

            detail="Metrics fetch failed"
        )
# =====================================
# PROBABILITY ROUTE
# =====================================
@router.post("/probability")
@limiter.limit("20/minute")
def probability(
    request: Request,
    req: ProbabilityRequest
):

    try:

        role = req.role.lower()

        level = req.level.lower()

        topic = req.topic.lower()

        pattern = req.pattern.lower()

        loader.load_resources()

        result = calculate_probability(

            data=loader.data,

            role=role,

            level=level,

            topic=topic,

            pattern=pattern
        )

        return {

            "topic_probability":
                round(
                    result[0] * 100,
                    2
                ),

            "pattern_probability":
                round(
                    result[1] * 100,
                    2
                ),

            "final_probability":
                round(
                    result[2] * 100,
                    2
                ),

            "confidence":
                result[3]
        }

    except Exception:

        logger.exception(
            "PROBABILITY ERROR"
        )

        raise HTTPException(
            status_code=500,
            detail="Probability calculation failed"
        )