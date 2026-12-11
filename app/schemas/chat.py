from enum import Enum
from pydantic import BaseModel, Field


class Confidence(str, Enum):
    high = "high"
    medium = "medium"
    low = "low"


class BotReply(BaseModel):
    answer: str = Field(description="Roman Urdu mein jawab, zyada se zyada 3 line")
    topic: str = Field(description="Sawal ka mauzoo, 1-2 lafz")
    confidence: Confidence = Field(description="Jawab par kitna yaqeen: high, medium ya low")
    follow_up: str = Field(description="Agla madadgar sawal, Roman Urdu mein, 1 jumla")