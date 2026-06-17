import pandas as pd
import joblib
from pathlib import Path
from app.core.logger import logger
model = None
le_role = None
le_level = None
le_target = None
data = None
BASE_DIR = Path(__file__).resolve().parents[3]

DATASET_PATH = (
    BASE_DIR
    / "ml"
    / "dataset"
    / "processed"
    / "interview_dataset.csv"
)

MODELS_PATH = (
    BASE_DIR
    / "ml"
    / "models"
    / "saved_models"
)
# =====================================
# LOAD DATASET
# =====================================

# =====================================
# LOAD RANDOMFOREST MODEL
# =====================================
def load_resources():

    global data
    global model
    global le_role
    global le_level
    global le_target

    if data is None:
        logger.info(
        "LOADING DATASET..."
        )
        data = pd.read_csv(
            DATASET_PATH
        )
        logger.info(
        "DATASET LOADED!"
        )

        for col in [
            "company",
            "role",
            "level",
            "topic",
            "pattern"
        ]:

            data[col] = (
                data[col]
                .astype(str)
                .str.lower()
                .str.strip()
            )

        data["target"] = (
            data["topic"]
            + " | "
            + data["pattern"]
        )

    if model is None:

        try:
            logger.info(
                "LOADING ML MODELS..."
            )
            model = joblib.load(
                MODELS_PATH / "target_model.pkl"
            )

        except Exception:

            logger.exception(
                "FAILED TO LOAD target_model.pkl"
            )

            model = None

    if le_role is None:

        try:

            le_role = joblib.load(
                MODELS_PATH / "le_role.pkl"
            )

        except Exception:

            logger.exception(
                "FAILED TO LOAD le_role.pkl"
            )

            le_role = None

    if le_level is None:

        try:

            le_level = joblib.load(
                MODELS_PATH / "le_level.pkl"
            )

        except Exception:

            logger.exception(
                "FAILED TO LOAD le_level.pkl"
            )

            le_level = None

    if le_target is None:

        try:

            le_target = joblib.load(
                MODELS_PATH / "le_target.pkl"
            )

        except Exception:

            logger.exception(
                "FAILED TO LOAD le_target.pkl"
            )

            le_target = None

    required_resources = [

        model,

        le_role,

        le_level,

        le_target
    ]

    if any(
        resource is None
        for resource in required_resources
    ):

        raise RuntimeError(
            "ML resources not loaded"
        )