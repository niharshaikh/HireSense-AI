
from io import BytesIO

import fitz
from docx import Document


def extract_resume_text(file_bytes: bytes, filename: str) -> str:
    """
    Extract text from PDF or DOCX resume files.
    """

    extension = filename.lower().rsplit(".", 1)[-1]

    if extension == "pdf":
        pdf_document = fitz.open(
            stream=file_bytes,
            filetype="pdf"
        )

        text = "\n".join(
            page.get_text() for page in pdf_document
        )

        pdf_document.close()
        return text.strip()

    elif extension == "docx":
        document = Document(BytesIO(file_bytes))

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
        )

        return text.strip()

    else:
        raise ValueError("Unsupported resume format")
