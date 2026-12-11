
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.nlp_processor import extract_named_entities
from app.services.resume_parser import extract_resume_text
from app.services.candidate_extractor import extract_candidate_info

router = APIRouter()

MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

    filename = file.filename or ""
    extension = filename.lower().rsplit(".", 1)[-1]

    if extension not in ["pdf", "docx"]:
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are allowed"
        )

    file_bytes = await file.read(MAX_FILE_SIZE + 1)

    if len(file_bytes) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size must not exceed 5 MB"
        )

    if extension == "pdf" and not file_bytes.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    if extension == "docx" and not file_bytes.startswith(b"PK"):
        raise HTTPException(
            status_code=400,
            detail="Invalid DOCX file"
        )

    try:
        extracted_text = extract_resume_text(
            file_bytes,
            filename
        )

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not read this resume. Please upload a valid file."
        )

    if not extracted_text:
        raise HTTPException(
            status_code=400,
            detail="No readable text found in this resume"
        )

    candidate_info = extract_candidate_info(extracted_text)
    named_entities = extract_named_entities(extracted_text)

    return {
        "message": "Resume uploaded and processed successfully",
        "filename": filename,
        "file_type": extension,
        "character_count": len(extracted_text),
        "text_extracted": True,
        "extracted_text": extracted_text,
        "candidate_information": candidate_info,
        "named_entities": named_entities
    }
