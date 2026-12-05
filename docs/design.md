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
User Login Details - UserID, User email, username, password (Hashed)
Exported Summaries - SummaryID, UserID, summary text
Exported Flashcards - FlashCardID, FlashCardSetID, UserID, Flashcard Question, Flashcard Answers (List of string to allow selection of answer), answerIndex
FlashCard Set - FlashCardSetID, UserID

### Data Objects
CreateUserRequest - UserEmail, Username, password, createdbyuserId
UpdateUserRequest - UserEmail, Username, password, updatedbyuserId
UserObject - UserId, UserEmail, Username

CreateSummaryRequest - UserId, plaintext
SaveSummaryRequest - UserId, plaintext
UpdateSummaryRequest - SummaryId, UserId, plaintext
SummaryResponse - Success (boolean), SummaryObject, ValidationErrors

CreateFlashCardsRequest - UserId, plaintext
SaveFlashCardRequest - UserId, FlashCardObject
UpdateFlashCardRequest - FlashCardId, UserId, FlashCardObject
FlashCardResponse - Success (boolean), FlashCardObject, ValidationErrors
## 5. API endpoints
| Method | Path | In | Out |
|Get|/getCurrentUser||UserID|
|Post|/createUser|CreateUserRequest|User Object|
|Post|/updateUser|UpdateUserRequest|User Object|
|Delete|/deleteUser|Guid|None|
|Get|/createSummary|CreateSummaryRequest|SummaryResponse|
|Post|/saveSummary|SaveSummaryRequest|SummaryResponse|
|Post|/updateSummary|UpdateSummaryRequest|SummaryResponse|
|Delete|/deleteSummary|Guid|None|
|Get|/createFlashCards|CreateFlashCardsRequest|FlashCardsResponse|
|Post|/saveFlashCard|SaveFlashCardRequest|FlashCardResponse|
|Post|/updateFlashCard|UpdateFlashCardRequest|FlashCardResponse|
|Delete|/deleteFlashCard|Guid|None|

## 6. Main flow
### Summary Flow
User logs in -> User inputs lecture slides -> If pdf, convert to string -> Then send it to gemini api with a preset prompt to generate summary. -> received by system then outputted to UI. -> User has a choice whether to save to db for future use or not.

### FlashCard Flow
User logs in -> User inputs lecture slides -> If pdf, convert to string -> Then send it to gemini api with a preset prompt to generate flashcards. -> received by system then outputted to UI. -> User has a choice whether to save to db for future use or not.

## 7. Risks
- Big files overload the preprocessoe
- Use of prohibited content (gemini should automatically restrict it though)
- Cost of API

## 8. Questions I can't answer yet
What are the file size limits?
what are the restrictions of API usage?
Should we handle user login on our db or use supabase auth?