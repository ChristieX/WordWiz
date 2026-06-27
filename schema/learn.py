from pydantic import BaseModel, Field
from typing import Optional

class WordRequest(BaseModel):
    word: str = Field(..., description="The word to generate information for")

class WordInfo(BaseModel):
    definition: str = Field(..., description="The definition of the word")
    antonym: Optional[str] = Field(None, description="An antonym of the word (if available)")
    synonym: Optional[str] = Field(None, description="A synonym of the word (if available)")
    example_usage: list[str] = Field(..., description="A list of example usage of the word")