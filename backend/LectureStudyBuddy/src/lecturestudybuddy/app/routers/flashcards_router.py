from fastapi import APIRouter
from lecturestudybuddy.app.schemas.flashcard_response import FlashcardRequest, FlashcardResponse
from lecturestudybuddy.app.services.ai_generation_service import AIGenerationService

FlashcardRouter = APIRouter(prefix="/api/v1/flashCards")

@FlashcardRouter.post("/generate")
async def generate_flashcards(request: FlashcardRequest):
    flashcards = await AIGenerationService.get_flashcards(request)
    return FlashcardResponse(
        **{
            "success": True,
            "flashcardSet": flashcards,
            "validationErrors": []
        }
    )
