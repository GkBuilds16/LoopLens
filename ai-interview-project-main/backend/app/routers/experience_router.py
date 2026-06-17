from app.core.rate_limiter import limiter
from fastapi import (
    APIRouter,
    Depends,
    Request
)
from sqlalchemy.orm import Session

from app.schemas.experience_schema import ExperienceRequest
from app.services.experience_service import (
    add_experience,
    get_experiences
)

from app.core.database import get_db

router = APIRouter(
    prefix="/experience",
    tags=["Experience"]
)


@router.post("/add")
@limiter.limit("5/minute")
def add_exp(
    request: Request,
    req: ExperienceRequest,
    db: Session = Depends(get_db)
):
    return add_experience(req, db)

@router.get("/")
@limiter.limit("30/minute")
def get_exp(
    request: Request,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):

    return get_experiences(
        db,
        skip,
        limit
    )