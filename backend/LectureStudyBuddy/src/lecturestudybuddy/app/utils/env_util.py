import os
from dotenv import load_dotenv
from lecturestudybuddy.consts import GEMINI_API_KEY
class EnvUtil():
    
    def get_gemini_api_key():
        load_dotenv()
        return os.getenv(GEMINI_API_KEY)