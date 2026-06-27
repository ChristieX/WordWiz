from chains.learn_chain import get_word_info

class LearnService:

    @staticmethod
    async def learn(word: str):
        return get_word_info(word)