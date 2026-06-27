from core.llm import model
from schema.quiz import Quiz
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

def generate_quiz(word: str) -> Quiz:

    parser = PydanticOutputParser(pydantic_object=Quiz)
    prompt = PromptTemplate(
        template="""
        provide an MCQ quiz about the given word:{word}, along with options, the correct answer and explaination why each option is right or wrong. /n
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

