import os
from dotenv import load_dotenv
from app.ml.engine import loader
from app.core.database import SessionLocal
load_dotenv()
from sqlalchemy import text
from fastapi import FastAPI
from app.core.rate_limiter import limiter
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.middleware.cors import (
    CORSMiddleware
)

from app.core.database import (
    Base,
    engine
)

# =====================================
# ROUTERS
# =====================================

from app.routers.predict_router import (
    router as predict_router
)

from app.routers.recommendation_router import (
    router as recommendation_router
)

from app.routers.nlp_router import (
    router as nlp_router
)

from app.routers.experience_router import (
    router as experience_router
)


# =====================================
# FASTAPI APP
# =====================================

app = FastAPI(
    

    title="AI Interview Intelligence API",

    version="0.1.0"
)


app.state.limiter = limiter

app.add_middleware(
    SlowAPIMiddleware
)
# =====================================
# DATABASE
# =====================================
# =====================================
# IMPORT MODELS
# =====================================


from app.models.experience import Experience
Base.metadata.create_all(
    bind=engine
)

# =====================================
# CORS
# =====================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=[
    os.getenv(
        "FRONTEND_URL",
        "http://localhost:3000"
    )
],

    allow_credentials=True,

    allow_methods=[
    "GET",
    "POST"
    ],

    allow_headers=["*"],
)

# =====================================
# ROOT
# =====================================
@app.get("/")
def root():

    return {

        "message": (
            "AI Interview Intelligence "
            "Backend Running"
        )
    }


# =====================================
# HEALTH CHECK
# =====================================
@app.get("/health")
def health():

    db_status = "connected"
    model_status = "loaded"

    try:

        db = SessionLocal()

        db.execute(
    text("SELECT 1")
)

        db.close()

    except Exception:

        db_status = "disconnected"

    try:

        loader.load_resources()

    except Exception:

        model_status = "not_loaded"

    return {

        "status": "healthy",

        "database": db_status,

        "model": model_status
    }
# =====================================
# REGISTER ROUTERS
# =====================================

# =====================================
# REGISTER ROUTERS
# =====================================

app.include_router(
    predict_router
)

app.include_router(
    recommendation_router
)

app.include_router(
    nlp_router
)

app.include_router(
    experience_router
)
