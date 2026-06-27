from core.llm import model
from schema.practice import PracticeResponse
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

parser = PydanticOutputParser(pydantic_object=PracticeResponse)
prompt = PromptTemplate(
    template="""
    provide a writting prompt for the user to use the word "{word}" in context there by helping them understand how it is used /n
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

def practice(word: str) :

    chain = prompt | model | parser
    response = chain.invoke({"word": word})
    return response

