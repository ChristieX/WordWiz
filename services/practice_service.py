from chains.practice import practice
from chains.eval_practice import evaluate_response

class PracticeService:

    @staticmethod
    async def practice(word: str):
        return practice(word)
    
    @staticmethod
    async def evaluate_response(word: str, question: str, response: str):
        return evaluate_response(word, question, response)
