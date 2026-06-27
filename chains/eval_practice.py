from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from core.llm import model
from schema.practice import PracticeEvaluationResponse


parser = PydanticOutputParser(pydantic_object=PracticeEvaluationResponse)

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