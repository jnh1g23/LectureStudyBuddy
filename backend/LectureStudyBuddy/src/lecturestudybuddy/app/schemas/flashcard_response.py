from pydantic import BaseModel
from lecturestudybuddy.app.schemas.crud_response import CrudResponse

class FlashcardRequest(BaseModel):
    extractedText: str
    numOfFlashcards: int

class Flashcard(BaseModel):
    question: str
    answerChoices: list[str]
    answerIndex: int

class FlashcardSet(BaseModel):
    flashcards: list[Flashcard]

class FlashcardResponse(CrudResponse):
    flashcardSet: FlashcardSet