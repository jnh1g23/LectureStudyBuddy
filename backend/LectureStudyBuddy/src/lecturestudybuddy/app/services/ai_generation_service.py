from google import genai
from lecturestudybuddy.app.exceptions import AIGenerationException
from lecturestudybuddy.app.schemas.summary_response import SummaryResponse
from lecturestudybuddy.app.schemas.flashcard_response import FlashcardSet, FlashcardRequest
from lecturestudybuddy.consts import SUMMARY_PROMPT, FLASHCARD_PROMPT
from lecturestudybuddy.app.utils.env_util import EnvUtil
import logging

logger = logging.getLogger(__name__)

class AIGenerationService:
    
    def get_summary(extractedText : str) -> str:
        try:
            client = genai.Client(api_key=EnvUtil.get_gemini_api_key())
            
            interaction = client.interactions.create(
                model='gemini-3.5-flash-lite',
                input=SUMMARY_PROMPT+extractedText,
                response_format={
                    "type": "text",                
                }
            )
        
            return interaction.output_text
        except Exception as e:
            logger.error(e)
            raise AIGenerationException(f"There was an issue with creating a summary. Please try again later.")

    def get_flashcards(flashcard_request: FlashcardRequest) -> FlashcardSet:
        try:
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
        except Exception as e:
            logger.error(e)
            raise AIGenerationException(f"There was an issue with creating the flashcards. Please try again later. \n Error Message: {str(e)}")