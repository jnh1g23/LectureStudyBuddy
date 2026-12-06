from fastapi import FastAPI
from lecturestudybuddy.app.routers.study_notes_router import StudyNotesRouter

app = FastAPI()

app.include_router(StudyNotesRouter)

@app.get("/")
async def health():
    return {"message": "Hello"}