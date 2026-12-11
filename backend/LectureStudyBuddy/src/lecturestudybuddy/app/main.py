from fastapi import FastAPI
from lecturestudybuddy.app.routers.study_notes_router import StudyNotesRouter
from lecturestudybuddy.app.routers.summary_router import SummaryRouter
from lecturestudybuddy.app.routers.flashcards_router import FlashcardRouter


app = FastAPI()

app.include_router(StudyNotesRouter)
app.include_router(SummaryRouter)
app.include_router(FlashcardRouter)

@app.get("/")
async def health():
    return {"message": "Hello"}