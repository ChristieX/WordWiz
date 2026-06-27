from pydantic import BaseModel, Field
from typing import List

class Quiz(BaseModel):
    question: str = Field(..., description="The quiz question")
    options: List[str] = Field(..., description="A list of answer options")
    answer: str = Field(..., description="The correct answer")
    explanation: List[str] = Field(..., description="A list of explanations for each answer option")