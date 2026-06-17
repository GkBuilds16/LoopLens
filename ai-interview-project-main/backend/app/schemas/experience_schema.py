from pydantic import (
    BaseModel,
    Field
)

from typing import Optional

# =====================================
# EXPERIENCE REQUEST
# =====================================

class ExperienceRequest(BaseModel):

    company: str

    role: str

    level: str

    description: str = Field(
    min_length=20,
    max_length=5000
    )

    pattern: Optional[str] = "unknown"