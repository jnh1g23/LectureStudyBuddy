from pydantic import BaseModel
from lecturestudybuddy.app.schemas.crud_response import CrudResponse
class TextExtractionResponse(CrudResponse):
    extractedText: str | None