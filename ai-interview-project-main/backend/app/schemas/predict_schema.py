from pydantic import BaseModel

# =====================================
# PREDICT REQUEST
# =====================================

class PredictRequest(BaseModel):

    role: str

    level: str


# =====================================
# PROBABILITY REQUEST
# =====================================

class ProbabilityRequest(BaseModel):

    role: str

    level: str

    topic: str

    pattern: str


# =====================================
# NLP REQUEST
# =====================================

class DiscussionRequest(BaseModel):

    discussion: str