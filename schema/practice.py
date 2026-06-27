from pydantic import BaseModel,Field

class PracticeRequest(BaseModel):
    word: str 

class PracticeResponse(BaseModel):
    prompt: str = Field(..., description="The writing prompt for the user to use the target word in context")

class PracticeEvaluationRequest(BaseModel):
    prompt: str
    target_word: str
    answer: str

class PracticeEvaluationResponse(BaseModel):
    score: int = Field(..., description="The score out of 10")
    feedback: str = Field(..., description="Feedback about the user's response")
    corrections: str = Field(..., description="Corrections made to the user's response")
    improved_version: str = Field(..., description="The improved version of the user's response")