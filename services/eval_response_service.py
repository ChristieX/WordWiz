from chains.eval_practice import evaluate_response

class EvalResponseService:

    @staticmethod
    async def evaluate_response(word: str, question: str, response: str):
        return evaluate_response(word, question, response)