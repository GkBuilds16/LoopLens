from app.core.logger import logger
from ml.nlp.semantic_predictor import (
    predict_topics
)

# =====================================
# ANALYZE DISCUSSION
# =====================================

def analyze_discussion(text):

    try:

        result = predict_topics(text)

        logger.info(
            f"PREDICT TOPICS RESULT: {result}"
        )

        return result

    except Exception:

        logger.exception(
            "NLP SERVICE ERROR"
        )

        return {

            "success": False,

            "topics": [],

            "matched_problems": [],

            "recommendations": []
        }