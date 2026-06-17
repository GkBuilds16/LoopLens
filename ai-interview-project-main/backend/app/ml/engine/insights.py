from app.core.logger import logger
from app.ml.engine import loader

# =====================================
# TOPIC INSIGHTS
# =====================================

def get_topic_insights(
    role,
    level
):

    try:
        loader.load_resources()
        role = role.lower().strip()
        level = level.lower().strip()

        filtered = loader.data[

            (loader.data["role"]== role)
            &
            (loader.data["level"] == level)
        ]

        total = len(filtered)

        if total == 0:

            return []

        # =============================
        # TOP TOPICS
        # =============================

        top_topics = (

            filtered["topic"]

            .value_counts()

            .head(5)
        )

        insights = []

        for topic, count in (
            top_topics.items()
        ):

            probability = round(

                (count / total) * 100,

                2
            )

            # =========================
            # TOP PATTERNS
            # =========================

            top_patterns = (

                filtered[
                    filtered["topic"]
                    == topic
                ]["pattern"]

                .value_counts()

                .head(3)

                .index

                .tolist()
            )

            insights.append({

                "topic": topic,

                "probability":
                    probability,

                "top_patterns":
                    top_patterns
            })

        return insights

    except Exception:

        logger.exception(
            "INSIGHTS ERROR"
        )

        return []