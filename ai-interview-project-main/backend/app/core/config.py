import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "AI Interview Intelligence Platform"

DATABASE_URL = os.getenv("DATABASE_URL")

MODEL_DIR = "app/ml/artifacts"

TARGET_MODEL_PATH = f"{MODEL_DIR}/target_model.pkl"

SENTENCE_MODEL = "all-MiniLM-L6-v2"

TOP_K_PROBLEMS = 10