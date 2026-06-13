from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
model=ChatGroq(model="llama-3.1-8b-instant",groq_api_key=groq_api_key)

parser = StrOutputParser()
prompt = PromptTemplate(
    template="""
    provide a writting prompt for the user to use the word "{word}" in context there by helping them understand how it is used /n

    IMPORTANT:
    - Return ONLY valid JSON
    - Do NOT include explanations
    - Do NOT use markdown (no ```json)
    """,
    input_variables=["word"],
    validate_template=True
)

def get_word_info(word: str) :

    chain = prompt | model | parser
    response = chain.invoke({"word": word})
    return response

print(get_word_info("luminous"))