# LectureStudyBuddy – Design

## 1. Problem
This application is used by those who would like to learn something, but dont like to sift through a large amount of content (such as lecture slides) that contain a lot of fluff. This application can help condense that larger amount of information, reduce the amount of fluff, while keeping the vital information. Flashcards can also be produced in order to test the user's knowledge.

## 2. Features (v1 only)
- Must have:
    - Log in authentication
    - File input (PPTX, PDF, or plaintext)
    - Output in form of plaintext of summary of information
    - Produces flashcards to test the knowledge strictly based on the information given
    - Exports stored in a DB to allwo users to revisit
- Later:
    - Export of flashcards to support import in apps such as Anki

## 3. Parts
```mermaid
flowchart LR
  UI[React front end] --> API[FastAPI]
  API --> AI[Gemini]
  API --> DB[(Database)]
```

## 4. Data
### Tables
Exported Summaries - SummaryID, UserID, summary text
Exported Flashcards - FlashCardID, FlashCardSetID, UserID, Flashcard Question, Flashcard Answers (List of string to allow selection of answer), answerIndex
FlashCard Set - FlashCardSetID, UserID

### Data Objects
GenerateSummaryRequest - plaintext
SaveSummaryRequest - plaintext
UpdateSummaryRequest - SummaryId, plaintext
SummaryResponse - Success (boolean), SummaryObject, ValidationErrors

CreateFlashCardsRequest - plaintext
SaveFlashCardRequest - FlashCardObject
UpdateFlashCardRequest - FlashCardId, FlashCardObject
FlashCardResponse - Success (boolean), FlashCardObject, ValidationErrors
## 5. API endpoints
| Method | Path | In | Out |
|Get|/users/current||Auth Token|
|Post|/studyNotes/extract|ExtractStudyNotesRequest|ExtractionResponse|
|Post|/summary/generate|GenerateSummaryRequest|SummaryResponse|
|Post|/summary|SaveSummaryRequest|SummaryResponse|
|Post|/summary/update|UpdateSummaryRequest|SummaryResponse|
|Delete|/summary/{id}|Guid|None|
|Post|/flashCards/create|CreateFlashCardsRequest|FlashCardsResponse|
|Post|/flashCards|SaveFlashCardRequest|FlashCardResponse|
|Post|/flashCards/update|UpdateFlashCardRequest|FlashCardResponse|
|Delete|/flashCards/{id}|Guid|None|

## 6. Main flow
User logs in -> User inputs lecture slides -> If pdf or pptx, convert to string -> User can choose between options to generate a summary and/or generate flashcards -> The request is then sent to gemini api with a predefined prompt -> Received back from gemini api and formatted and displayed to the UI -> User then has an option to save it to the DB for future use

## 7. Risks
- Big files overload the preprocessoe
- Use of prohibited content (gemini should automatically restrict it though)
- Cost of API

## 8. Questions I can't answer yet
What are the file size limits?
what are the restrictions of API usage?
Should we handle user login on our db or use supabase auth?