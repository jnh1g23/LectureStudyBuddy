from google import genai
from lecturestudybuddy.app.schemas.summary_response import SummaryResponse
from lecturestudybuddy.app.schemas.flashcard_response import FlashcardSet, FlashcardRequest
from lecturestudybuddy.consts import SUMMARY_PROMPT, FLASHCARD_PROMPT
from lecturestudybuddy.app.utils.env_util import EnvUtil

class AIGenerationService:
    async def get_summary(extractedText : str) -> str:
        client = genai.Client(api_key=EnvUtil.get_gemini_api_key())
        
        interaction = client.interactions.create(
            model='gemini-3.5-flash-lite',
            input=SUMMARY_PROMPT+extractedText,
            response_format={
                "type": "text",                
            }
        )
    
        return interaction.output_text

    async def get_flashcards(flashcard_request: FlashcardRequest) -> FlashcardSet:
            client = genai.Client(api_key=EnvUtil.get_gemini_api_key())
            
            interaction = client.interactions.create(
                model='gemini-3.5-flash-lite',
                input=FLASHCARD_PROMPT.format(num_flashcards=flashcard_request.numOfFlashcards)+flashcard_request.extractedText,
                response_format={
                    "type": "text",
                    "mime_type": "application/json",
                    "schema": FlashcardSet.model_json_schema()
                }
            )
        
            return FlashcardSet.model_validate_json(interaction.output_text)