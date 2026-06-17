from app.core.database import Base
from sqlalchemy import (

    Column,

    Integer,

    String,

    DateTime
)
from datetime import (
    datetime,
    timezone
)


# =====================================
# EXPERIENCE MODEL
# =====================================

class Experience(Base):

    __tablename__ = "experiences"

    # =================================
    # PRIMARY KEY
    # =================================

    id = Column(

        Integer,

        primary_key=True,

        index=True
    )

    # =================================
    # BASIC INFO
    # =================================

    company = Column(
        String
    )

    role = Column(
        String
    )

    level = Column(
        String
    )

    # =================================
    # USER INPUT
    # =================================

    pattern = Column(
        String,
        default="unknown"
    )

    description = Column(
        String
    )

    # =================================
    # AI METADATA
    # =================================

    extracted_topics = Column(
        String,
        default=""
    )

    ai_confidence = Column(
        String,
        default="unknown"
    )

    # =================================
    # TIMESTAMP
    # =================================
    created_at = Column(

    DateTime(timezone=True),

    default=lambda: datetime.now(
        timezone.utc
    )
)