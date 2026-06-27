from fastapi import APIRouter

# from schema.learn import WordRequest
from schema.learn import WordRequest
from services.quiz_service import QuizService

router = APIRouter(
    prefix="/quiz",
    tags=["Quiz"]
)

@router.post("/")
async def generate_quiz(request: WordRequest):

    result = await QuizService.generate_quiz(
        request.word
    )

    return result