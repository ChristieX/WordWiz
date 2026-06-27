from chains.quiz_chain import generate_quiz

class QuizService:

    @staticmethod
    async def generate_quiz(word: str):
        return generate_quiz(word)