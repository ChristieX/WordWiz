from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from typing import List

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

class Quiz(BaseModel):
    question: str = Field(..., description="The quiz question")
    options: List[str] = Field(..., description="A list of answer options")
    answer: str = Field(..., description="The correct answer")
    explanation: List[str] = Field(..., description="A list of explanations for each answer option")

def get_word_info(word: str) -> Quiz:

    parser = PydanticOutputParser(pydantic_object=Quiz)
    prompt = PromptTemplate(
        template="""
        provide an MCQ quiz about the given word:{word}, along with options, the correct answer and explaination for each option. /n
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
    response = chain.invoke({"word": word})
    return response

print(get_word_info("hello"))