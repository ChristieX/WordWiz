from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import Optional

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

class WordInfo(BaseModel):
    definition: str = Field(..., description="The definition of the word")
    antonym: Optional[str] = Field(None, description="An antonym of the word (if available)")
    synonym: Optional[str] = Field(None, description="A synonym of the word (if available)")
    example_usage: list[str] = Field(..., description="A list of example usage of the word")
def get_word_info(word: str) -> WordInfo:

    parser = PydanticOutputParser(pydantic_object=WordInfo)
    prompt = PromptTemplate(
        template="""
        provide the definition, antonym, synonym, and example usage of the given word in different contexts: {word}. /n
        {format_instructions}
        IMPORTANT:
        - Return ONLY valid JSON
        - Do NOT include explanations
        - Do NOT use markdown (no ```json)
        """,
        input_variables=["word"],
        partial_variables={"format_instructions": parser.get_format_instructions()},
        validate_template=True
    )
    chain = prompt | model | parser
    response = model.invoke(prompt.format(word="hello"))
    print(response.content)

get_word_info("hello")