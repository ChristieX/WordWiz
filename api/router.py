from fastapi import APIRouter

from api.routes.learn_route import router as learn_router
from api.routes.practice_route import router as practice_router
from api.routes.quiz_route import router as quiz_router

router = APIRouter()

router.include_router(learn_router)
router.include_router(practice_router)
router.include_router(quiz_router)