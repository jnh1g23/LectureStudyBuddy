from fastapi import APIRouter, HTTPException, UploadFile
from lecturestudybuddy.app.services.text_extraction_service import TextExtractionService
from lecturestudybuddy.app.schemas.text_extraction_response import TextExtractionResponse
from lecturestudybuddy.app.exceptions import ExtractionException, CorruptFileException

StudyNotesRouter = APIRouter(prefix="/api/v1/studyNotes")
prohibitedFileTypes = ["application/pdf", "application/vnd.openxmlformats-officedocument.presentationml.presentation"]


@StudyNotesRouter.post("/extract", response_model=TextExtractionResponse)
def extractStudyNotes(file: UploadFile) -> TextExtractionResponse:
    try:
        if (file.content_type in prohibitedFileTypes):
            return TextExtractionResponse(
                **{
                "success" : True,
                "extractedText": TextExtractionService.ExtractTextFromFile(file),
                "validationErrors" : []
                })
        else:
            raise HTTPException(status_code=415, detail="Unable to extract due to unsupported file type.")
    except ExtractionException as e:
        raise HTTPException(status_code=500, detail=str(e))
    except CorruptFileException as e:
            raise HTTPException(status_code=422, detail=str(e))