from fastapi import APIRouter, HTTPException
from lecturestudybuddy.app.exceptions import AIGenerationException
from lecturestudybuddy.app.services.ai_generation_service import AIGenerationService
from lecturestudybuddy.app.schemas.summary_response import SummaryRequest, SummaryResponse

SummaryRouter = APIRouter(prefix="/api/v1/summary")

@SummaryRouter.post("/generate")
async def generate_summary(summary_request : SummaryRequest):
    try:
        summary = await AIGenerationService.get_summary(summary_request.extractedText)
        return SummaryResponse(**{
            "success": True,
            "summary_text": summary,
            "validationErrors": []
        })
    except AIGenerationException as e:
        raise HTTPException(status_code=500, detail=str(e))