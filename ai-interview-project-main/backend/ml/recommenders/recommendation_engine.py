import pandas as pd
from pathlib import Path
from app.core.logger import logger

from app.utils.leetcode import (
    generate_leetcode_slug
)

# =====================================
# LOAD DATASET
# =====================================
BASE_DIR = Path(__file__).resolve().parents[2]

DATASET_PATH = (
    BASE_DIR
    / "dataset"
    / "processed"
    / "full_leetcode_dataset.csv"
)
logger.info(
    "LOADING RECOMMENDATION DATASET..."
)
df = pd.read_csv(
    DATASET_PATH
)

# remove duplicates
df = df.drop_duplicates()

logger.info(
    "RECOMMENDATION DATASET LOADED!"
)

# =====================================
# RECOMMENDATION FUNCTION
# =====================================

def get_recommendations(

    topic,

    limit=10
):

    try:

        # ---------------------------------
        # FILTER TOPIC
        # ---------------------------------

        filtered = df[

            df["topic"].str.lower()
            ==
            topic.lower()
        ]

        # ---------------------------------
        # REMOVE DUPLICATES
        # ---------------------------------

        filtered = filtered.drop_duplicates(

            subset=["problem"]
        )

        # ---------------------------------
        # DIFFICULTY SORTING
        # ---------------------------------

        difficulty_order = {

            "Easy": 1,

            "Medium": 2,

            "Hard": 3
        }

        filtered = filtered.copy()

        filtered["difficulty_rank"] = (

            filtered["difficulty"]
            .map(difficulty_order)
        )

        filtered = filtered.sort_values(

            by="difficulty_rank"
        )

        # ---------------------------------
        # CREATE RESULTS
        # ---------------------------------

        recommendations = []

        for _, row in (

            filtered.head(limit)
            .iterrows()
        ):

            recommendations.append({

                "problem": row["problem"],

                "difficulty": row["difficulty"],

                "topic": row["topic"],

                "leetcode_link": (
                    "https://leetcode.com/problems/"
                    + generate_leetcode_slug(
                        row["problem"]
                    )
                    + "/"
                )
            })

        return {

            "success": True,

            "topic": topic,

            "count": len(recommendations),

            "recommendations": recommendations
        }

    except Exception:

        logger.exception(
            "RECOMMENDATION ENGINE ERROR"
        )

        return {

            "success": False,

            "error":
                "Recommendation generation failed"
        }