from fastapi import FastAPI
from lecturestudybuddy.app.routers.study_notes_router import StudyNotesRouter
from lecturestudybuddy.app.routers.summary_router import SummaryRouter


app = FastAPI()

app.include_router(StudyNotesRouter)
app.include_router(SummaryRouter)

@app.get("/")
async def health():
    return {"message": "Hello"}