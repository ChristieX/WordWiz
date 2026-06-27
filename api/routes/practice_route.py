from fastapi import APIRouter

from schema.practice import PracticeRequest
from services.practice_service import PracticeService

router = APIRouter(
    prefix="/practice",
    tags=["Practice"]
)

@router.post("/")
async def practice(request: PracticeRequest):
    result = await PracticeService.practice(
        request.word
    )
    return result

@router.post("/practice_evaluation")
async def practice_evaluation(word: str, question: str, response: str):
    result = await PracticeService.evaluate_response(
        word,
        question,
        response
    )
    return result