from enum import Enum
from pydantic import BaseModel, Field


class Sentiment(str, Enum):
    positive = "positive"
    negative = "negative"
    neutral = "neutral"


class ReviewAnalysis(BaseModel):
    sentiment: Sentiment
    reason: str = Field(description="Sentiment ki wajah, sirf 1 chhota jumla")


class ExpenseItem(BaseModel):
    name: str = Field(description="Kharche ka naam")
    amount: int = Field(description="Rakam rupay mein, sirf number")


class ExpenseReport(BaseModel):
    items: list[ExpenseItem]