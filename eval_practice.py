from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

class Score(BaseModel):
    score: int = Field(..., description="The score out of 10")
    feedback: str = Field(..., description="Feedback about the user's response")
    corrections: str = Field(..., description="Corrections made to the user's response")
    improved_version: str = Field(..., description="The improved version of the user's response")

parser = PydanticOutputParser(pydantic_object=Score)

prompt = PromptTemplate(
    input_variables=["word", "question", "response"],
    template="""
    You are an English vocabulary trainer.

    The user was asked to answer the following writing prompt using the word in context: 
    question: "{question}"
    Target word: "{word}"

    User response:
    "{response}"

    Evaluate:
    1. Did they use the word correctly?
    2. Is grammar correct?
    3. Clarity and vocabulary quality
    /n 
    {format_instructions}
    """,
    partial_variables={"format_instructions": parser.get_format_instructions()},
    validate_template=True
)

def evaluate_response(word, question, response):
    chain = prompt | model | parser
    return chain.invoke({
        "word": word,
        "question": question,
        "response": response

    })

print(evaluate_response("luminous", "Write a short story about a summer night on a beach. Describe the stars as being luminous in the dark sky.", "The luminous star was visible in the night sky."))