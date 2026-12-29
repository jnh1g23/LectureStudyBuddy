import os
from dotenv import load_dotenv
from lecturestudybuddy.consts import GEMINI_API_KEY, LOG_LEVEL
class EnvUtil():
    
    def get_gemini_api_key():
        load_dotenv()
        return os.getenv(GEMINI_API_KEY)

    def get_log_level():
            load_dotenv()
            return os.getenv(LOG_LEVEL)