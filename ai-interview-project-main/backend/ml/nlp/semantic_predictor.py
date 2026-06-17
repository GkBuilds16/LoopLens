import joblib
import pandas as pd
from pathlib import Path
from app.core.logger import logger
from sentence_transformers import (
    SentenceTransformer
)

from sklearn.metrics.pairwise import (
    cosine_similarity
)
from app.utils.leetcode import (
    generate_leetcode_slug
)
# =====================================
# GLOBAL MODEL CACHE
# =====================================
BASE_DIR = Path(__file__).resolve().parents[2]

MODELS_PATH = (
    BASE_DIR
    / "models"
    / "saved_models"
)

DATASET_PATH = (
    BASE_DIR
    / "dataset"
    / "processed"
    / "full_leetcode_dataset.csv"
)
model = None

# =====================================
# LAZY LOAD MODEL
# =====================================

def get_model():

    global model

    if model is None:

        logger.info(
            "\nLOADING SENTENCE MODEL...\n"
        )

        model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        logger.info(

            "SENTENCE MODEL LOADED!"
        )

    return model
# =====================================
# LOAD NLP FILES
# =====================================

logger.info("\nLOADING NLP MODELS...\n")

embeddings = joblib.load(
    MODELS_PATH / "problem_embeddings.pkl"
)
import numpy as np

embeddings = np.array(
    embeddings
)
problem_texts = joblib.load(
    MODELS_PATH / "problem_texts.pkl"
)

problem_topic_map = joblib.load(
    MODELS_PATH / "problem_topic_map.pkl"
)

# =====================================
# LOAD LEETCODE DATASET
# =====================================

leetcode_df = pd.read_csv(
    DATASET_PATH
)

# =====================================
# LOAD SENTENCE MODEL
# =====================================



logger.info("NLP MODELS LOADED!\n")

# =====================================
# RECOMMENDATION FUNCTION
# =====================================

def recommend_problems(topics):

    recommendations = []

    for _, row in leetcode_df.iterrows():

        topic = row["topic"]

        if topic in topics:

            recommendations.append({

                "problem": row["problem"],

                "difficulty": row["difficulty"],

                "topic": topic,

                "leetcode_link": (
                    "https://leetcode.com/problems/"
                    +
                    generate_leetcode_slug(
                    row["problem"]
                    )
                    + "/"
                )
            })

    # =================================
    # REMOVE DUPLICATES
    # =================================

    seen = set()

    unique_recommendations = []

    for r in recommendations:

        key = r["problem"]

        if key not in seen:

            seen.add(key)

            unique_recommendations.append(r)

    return unique_recommendations[:10]

# =====================================
# MAIN NLP FUNCTION
# =====================================

def predict_topics(text):

    try:

        # ---------------------------------
        # CREATE EMBEDDING
        # ---------------------------------

        query_embedding = get_model().encode(
            [text],
            normalize_embeddings=True
)

        # ---------------------------------
        # COSINE SIMILARITY
        # ---------------------------------

        similarities = cosine_similarity(

            query_embedding,

            embeddings
        )[0]
        logger.info("\nMAX SIMILARITY:")
        logger.info(similarities.max())
        # ---------------------------------
        # TOP MATCHES
        # ---------------------------------

        top_indices = (

            similarities
            .argsort()[-10:][::-1]
        )

        matched_problems = []

        topic_scores = {}

        # ---------------------------------
        # PROCESS MATCHES
        # ---------------------------------

        for idx in top_indices:

            similarity_score = similarities[idx]

            # ignore weak matches
            if similarity_score < 0.2:

                continue

            problem = problem_texts[idx]

            matched_problems.append({

                "problem": problem,

            "score": float(
    round(
        float(similarity_score),
        3
    )
)
            })

            # get topics
            topics = problem_topic_map[
                problem
            ]

            for topic in topics:

                if topic not in topic_scores:

                    topic_scores[topic] = 0

                topic_scores[topic] += (
                    similarity_score
                )

        # ---------------------------------
        # SORT TOPICS
        # ---------------------------------

        sorted_topics = sorted(

            topic_scores.items(),

            key=lambda x: x[1],

            reverse=True
        )

        # ---------------------------------
        # TOPIC NAMES
        # ---------------------------------

        top_topic_names = [

            topic
            for topic, _
            in sorted_topics[:5]
        ]

        # ---------------------------------
        # RECOMMENDATIONS
        # ---------------------------------

        recommendations = recommend_problems(
            top_topic_names
        )

        return {

            "success": True,

            "topics": [

                {
    "topic": topic,

    "confidence": float(
        round(
            float(score),
            2
        )
    )
}
                for topic, score
                in sorted_topics[:10]
            ],

            "matched_problems": (

                matched_problems[:5]
            ),

            "recommendations": (
                recommendations
            )
        }

    except Exception:

        logger.exception(
            "SEMANTIC PREDICTOR ERROR"
        )

    return {

        "success": False,

        "error":
            "Semantic prediction failed"
    }