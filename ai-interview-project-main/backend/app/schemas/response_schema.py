from pydantic import BaseModel

from typing import List


class PredictionItem(BaseModel):

    pair: str

    probability: float

    ml_prob: float
    
    smart_score: float


class TopicInsight(BaseModel):

    topic: str

    probability: float

    top_patterns: List[str]


class PredictionResponse(BaseModel):

    predictions: List[PredictionItem]

    topic_insights: List[TopicInsight]