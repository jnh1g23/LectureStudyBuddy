from pydantic import BaseModel

class TextExtractionResponse(BaseModel):
    success: bool
    extractedText: str | None
    validationErrors: list[str] | None