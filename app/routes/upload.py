from fastapi import APIRouter, UploadFile, File
import shutil

from app.services.embedding import store_embeddings
from app.services.pdf_loader import load_pdf

router = APIRouter()

@router.post("/upload/")
async def upload_file(file: UploadFile = File(...)):
    file_location = f"uploads/{file.filename}"

    # Save the uploaded file
    with open(file_location, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Load the PDF
    documents = load_pdf(file_location)

    # Store embeddings
    store_embeddings(documents)
    return {"message": f"{file.filename} uploaded successfully."}