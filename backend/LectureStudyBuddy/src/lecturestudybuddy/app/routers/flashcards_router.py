from fastapi import APIRouter, HTTPException
from lecturestudybuddy.app.exceptions import AIGenerationException
from lecturestudybuddy.app.schemas.flashcard_response import FlashcardRequest, FlashcardResponse
from lecturestudybuddy.app.services.ai_generation_service import AIGenerationService

FlashcardRouter = APIRouter(prefix="/api/v1/flashCards")

@FlashcardRouter.post("/generate")
async def generate_flashcards(request: FlashcardRequest):
    try:
        flashcards = await AIGenerationService.get_flashcards(request)
        
        return FlashcardResponse(
            **{
                "success": True,
                "flashcardSet": flashcards,
                "validationErrors": []
            }
        )
    except AIGenerationException as e:
        raise HTTPException(status_code=500, detail=str(e))
