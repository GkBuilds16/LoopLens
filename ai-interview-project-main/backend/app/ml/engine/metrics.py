import json
from pathlib import Path

from app.core.logger import logger
# =====================================
# PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parents[3]

METRICS_PATH = (
    BASE_DIR
    / "ml"
    / "models"
    / "saved_models"
    / "metrics.json"
)

# =====================================
# LOAD METRICS SAFELY
# =====================================

metrics = {

    "model": "Not Available",

    "dataset_size": 0,

    "num_classes": 0,

    "top_1_accuracy": 0,

    "top_3_accuracy": 0
}
if METRICS_PATH.exists():

    try:

        with open(
            METRICS_PATH,
            "r"
        ) as f:

            metrics = json.load(f)

    except Exception as e:

        logger.exception(
            f"METRICS LOAD FAILED: {str(e)}"
        )
# =====================================
# GET METRICS
# =====================================

def get_model_metrics():

    return metrics