from fastapi import UploadFile
from pypdf import PdfReader
from lecturestudybuddy.app.exceptions import ExtractionException
from pptx import Presentation
import logging

logger = logging.getLogger(__name__)

class TextExtractionService:
    def ExtractTextFromFile(uploadedFile: UploadFile) -> str | None:
        try:
            extractedText = ""
            if (uploadedFile.content_type == "application/pdf"):
                reader = PdfReader(uploadedFile.file)
                for i, page in enumerate(reader.pages):
                    extractedText += page.extract_text()+ "\n"
                
            elif (uploadedFile.content_type == "application/vnd.openxmlformats-officedocument.presentationml.presentation"):
                pres = Presentation(uploadedFile.file)
                for i, slide in enumerate(pres.slides):
                    for shape in slide.shapes:
                        if hasattr(shape, "text"):
                            extractedText += shape.text
            return extractedText
        except Exception as e:
            logger.error(e)
            raise ExtractionException("There was an issue extracting the text from the file you provided")