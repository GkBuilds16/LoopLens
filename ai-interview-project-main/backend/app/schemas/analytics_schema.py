from pydantic import BaseModel


class ProbabilityRequest(BaseModel):
    role: str
    level: str
    topic: str
    pattern: str