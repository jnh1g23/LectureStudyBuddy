from google import genai
from lecturestudybuddy.app.schemas.summary_response import SummaryResponse 
from lecturestudybuddy.consts import SUMMARY_PROMPT
from lecturestudybuddy.app.utils.env_util import EnvUtil

class AIGenerationService:
    async def get_summary(extractedText : str) -> SummaryResponse:
        client = genai.Client(api_key=EnvUtil.get_gemini_api_key())
        
        interaction = client.interactions.create(
            model='gemini-3.5-flash-lite',
            input=SUMMARY_PROMPT+extractedText,
            response_format={
                "type": "text",                
            }
        )
    
        return interaction.output_text