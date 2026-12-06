from fastapi import UploadFile
from pypdf import PdfReader
from lecturestudybuddy.app.exceptions import ExtractionException

class TextExtractionService:
    def ExtractTextFromFile(uploadedFile: UploadFile) -> str | None:
        try:
            if (uploadedFile.content_type == "application/pdf"):
                reader = PdfReader(uploadedFile.file)
                extractedText = ""
                for i, page in enumerate(reader.pages):
                    extractedText += f"Page {i+1}\n"
                    extractedText += page.extract_text()+ "\n"
                return extractedText
        except:
            raise ExtractionException("There was an issue extracting the text from the file you provided")