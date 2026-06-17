import numpy as np
import pandas as pd

from collections import defaultdict

from app.ml.engine import loader
from app.core.logger import logger


# =====================================
# PREPARE INPUT
# =====================================

def prepare_input(
    role: str,
    level: str
):

    loader.load_resources()

    role = role.lower().strip()
    level = level.lower().strip()

    if role not in loader.le_role.classes_:

        raise ValueError(
            f"Unsupported role '{role}'. "
            f"Supported roles: "
            f"{list(loader.le_role.classes_)}"
        )

    if level not in loader.le_level.classes_:

        raise ValueError(
            f"Unsupported level '{level}'. "
            f"Supported levels: "
            f"{list(loader.le_level.classes_)}"
        )

    role_enc = (
        loader.le_role.transform(
            [role]
        )[0]
    )

    level_enc = (
        loader.le_level.transform(
            [level]
        )[0]
    )

    X = pd.DataFrame({

        "role_enc": [role_enc],

        "level_enc": [level_enc]
    })

    return X


# =====================================
# TOP 3 PREDICTIONS
# =====================================

def generate_predictions(
    role: str,
    level: str
):

    try:

        loader.load_resources()

        X = prepare_input(
            role,
            level
        )

        probs = (
            loader.model
            .predict_proba(X)[0]
        )

        top_idx = np.argsort(
            probs
        )[-3:][::-1]

        predictions = []

        for idx in top_idx:

            pair = (
                loader.le_target
                .inverse_transform(
                    [idx]
                )[0]
            )

            probability = round(
                float(
                    probs[idx] * 100
                ),
                2
            )

            predictions.append({

                "pair": pair,

                "probability": probability,

                "ml_prob": probability,
                
                "smart_score": round(
                    probability * 0.9,
                    2
                )
            })

        return predictions

    except Exception as e:

        logger.exception(
            f"PREDICTION ERROR: {str(e)}"
        )

        return []


# =====================================
# TOPIC PROBABILITIES
# =====================================

def generate_topic_probabilities(
    role: str,
    level: str
):

    try:

        loader.load_resources()

        X = prepare_input(
            role,
            level
        )

        probs = (
            loader.model
            .predict_proba(X)[0]
        )

        topic_scores = defaultdict(
            float
        )

        for idx, prob in enumerate(
            probs
        ):

            pair = (
                loader.le_target
                .inverse_transform(
                    [idx]
                )[0]
            )

            topic = (
                pair
                .split("|")[0]
                .strip()
            )

            topic_scores[topic] += (
                float(prob) * 100
            )

        total = sum(
            topic_scores.values()
        )

        ranked_topics = sorted(

            topic_scores.items(),

            key=lambda x: x[1],

            reverse=True
        )

        results = []

        for rank, (
            topic,
            probability
        ) in enumerate(

            ranked_topics,

            start=1
        ):

            normalized_probability = (
                probability / total
            ) * 100 if total > 0 else 0

            results.append({

                "rank": rank,

                "topic": topic,

                "probability": round(
                    normalized_probability,
                    2
                )
            })

        return results

    except Exception as e:

        logger.exception(
            f"TOPIC PROBABILITY ERROR: {str(e)}"
        )

        return []