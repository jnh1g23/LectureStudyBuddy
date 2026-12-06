from fastapi import APIRouter, UploadFile
from lecturestudybuddy.app.services.text_extraction_service import TextExtractionService
from lecturestudybuddy.app.schemas.text_extraction_response import TextExtractionResponse
from lecturestudybuddy.app.exceptions import ExtractionException

StudyNotesRouter = APIRouter(prefix="/api/v1/studyNotes")
prohibitedFileTypes = ["application/pdf", "application/vnd.openxmlformats-officedocument.presentationml.presentation"]


@StudyNotesRouter.post("/extract", response_model=TextExtractionResponse)
async def extractStudyNotes(file: UploadFile) -> TextExtractionResponse:
    try:
        if (file.content_type in prohibitedFileTypes):
            return TextExtractionResponse(
                **{
                "success" : True,
                "extractedText": TextExtractionService.ExtractTextFromFile(file),
                "validationErrors" : []
                })
    except ExtractionException as e:
        return TextExtractionResponse(
                        **{
                        "success" : False,
                        "extractedText": None,
                        "validationErrors" : [e]
                        })
        
