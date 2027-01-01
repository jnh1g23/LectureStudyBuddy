from fastapi import UploadFile
from pypdf import PdfReader
from pypdf.errors import PdfReadError
from zipfile import BadZipFile
from lecturestudybuddy.app.exceptions import ExtractionException, CorruptFileException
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
                    extractedText+= f"Slide {i+1}" + "\n"
                    for shape in slide.shapes:
                        if hasattr(shape, "text"):
                            extractedText += shape.text
                        extractedText += "\n"
            return extractedText
        except (PdfReadError, BadZipFile) as e:
            logger.exception(e)
            raise CorruptFileException("The file provided is corrupted. Please try another file or try again.")
        except Exception as e:
            logger.exception(e)
            raise ExtractionException("There was an issue extracting the text from the file you provided")