from app.models.experience import (
    Experience
)

from app.services.nlp_service import (
    analyze_discussion
)

from app.services.recommendation_service import (
    get_recommendations
)
from app.core.logger import logger
# =====================================
# ADD EXPERIENCE
# =====================================
def add_experience(req, db):

    # =================================
    # NLP ANALYSIS
    # =================================

    nlp_result = analyze_discussion(
        req.description
    )

    logger.info(
        f"NLP RESULT: {nlp_result}"
    )

    # =================================
    # SAFE EXTRACTION
    # =================================

    topics = nlp_result.get(
        "topics",
        []
    )

    matched_problems = nlp_result.get(
        "matched_problems",
        []
    )

    extracted_topics = []

    # =================================
    # EXTRACT TOPICS
    # =================================

    for item in topics:

        if isinstance(item, dict):

            extracted_topics.append(
                item.get(
                    "topic",
                    "unknown"
                )
            )

    topics_string = ", ".join(
        extracted_topics
    )

    if len(extracted_topics) >= 3:

        confidence = "High"

    elif len(extracted_topics) >= 1:

        confidence = "Medium"

    else:

        confidence = "Low"

            # =================================
    # SAVE EXPERIENCE
    # =================================

    exp = Experience(

        company=req.company,

        role=req.role,

        level=req.level,

        pattern=req.pattern,

        description=req.description,

        extracted_topics=topics_string,

        ai_confidence=confidence
    )

    try:

        db.add(exp)

        db.commit()

        db.refresh(exp)

    except Exception as e:

        db.rollback()

        logger.exception(
            f"DATABASE SAVE ERROR: {str(e)}"
        )

        raise

    # =================================
    # RECOMMENDATIONS
    # =================================

    recommendations = []

    seen_problems = set()

    for topic in extracted_topics[:3]:

        result = get_recommendations(
            topic
        )

        if result.get("success"):

            for rec in result.get(
                "recommendations",
                []
            ):

                problem_name = rec[
                    "problem"
                ]

                if (
                    problem_name
                    not in seen_problems
                ):

                    recommendations.append(
                        rec
                    )

                    seen_problems.add(
                        problem_name
                    )

                if len(
                    recommendations
                ) >= 10:

                    break

        if len(
            recommendations
        ) >= 10:

            break

    # =================================
    # RESPONSE
    # =================================

    return {

        "message":
            "Experience saved",

        "id":
            exp.id,

        "ai_analysis": {

            "topics":
                topics,

            "matched_problems":
                matched_problems,

            "recommendations":
                recommendations
        }
    }
def get_experiences(
    db,
    skip: int = 0,
    limit: int = 50
):

    return (
        db.query(Experience)
        .offset(skip)
        .limit(limit)
        .all()
    )