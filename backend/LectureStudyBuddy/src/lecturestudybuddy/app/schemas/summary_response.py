from pydantic import BaseModel
from lecturestudybuddy.app.schemas.crud_response import CrudResponse

class SummaryRequest(BaseModel):
    extractedText: str
    
class SummaryResponse(CrudResponse):
    summary_text: str