from fastapi import FastAPI
from lecturestudybuddy.app.routers.study_notes_router import StudyNotesRouter
from lecturestudybuddy.app.routers.summary_router import SummaryRouter
from lecturestudybuddy.app.routers.flashcards_router import FlashcardRouter
from lecturestudybuddy.app.utils.env_util import EnvUtil
from lecturestudybuddy.app.logging_config import configure_logging

configure_logging(EnvUtil.get_log_level())
app = FastAPI()

app.include_router(StudyNotesRouter)
app.include_router(SummaryRouter)
app.include_router(FlashcardRouter)

@app.get("/")
async def health():
    return {"message": "Hello"}