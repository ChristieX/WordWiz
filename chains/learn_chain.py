from core.llm import model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from schema.learn import WordInfo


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
    response = chain.invoke({"word": word})
    return response