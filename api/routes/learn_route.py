from fastapi import APIRouter

from schema.learn import WordRequest
from services.learn_service import LearnService

router = APIRouter(
    prefix="/learn",
    tags=["Learn"]
)

@router.post("/")
async def learn(request: WordRequest):
    result = await LearnService.learn(
        request.word
    )
    return result