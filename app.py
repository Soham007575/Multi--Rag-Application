from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import uuid

from pydantic import BaseModel, HttpUrl

from src.online_loader import (
    load_website,
    load_wikipedia,
    load_arxiv,
    load_youtube,
    load_sitemap
)

app = FastAPI()


""" only save files input from web application """  

# Permanent document storage location
DOCUMENT_DIR = Path(r"S:\AI Projects\Multi_Source_Rag\Documents")

# Automatically create folder if it doesn't exist
DOCUMENT_DIR.mkdir(parents=True, exist_ok=True)


@app.post("/upload")
async def upload_documents(files: list[UploadFile] = File(...)):

    uploaded_files = []

    for file in files:

        # Generate unique filename to avoid overwriting
        extension = Path(file.filename).suffix
        filename = f"{uuid.uuid4().hex}{extension}"

        file_path = DOCUMENT_DIR / filename

        try:
            with file_path.open("wb") as buffer:
                shutil.copyfileobj(file.file, buffer)

            uploaded_files.append({
                "filename": file.filename,
                "saved_path": str(file_path)
            })

        finally:
            await file.close()

    return {
        "message": "Documents uploaded successfully!",
        "total_files": len(uploaded_files),
        "files": uploaded_files
    }




app = FastAPI()


class SourceRequest(BaseModel):
    source_type: str
    source: str


@app.post("/add-online-source")
def add_online_source(request: SourceRequest):

    if request.source_type == "website":
        documents = load_website(request.source)

    elif request.source_type == "wikipedia":
        documents = load_wikipedia(request.source)

    elif request.source_type == "arxiv":
        documents = load_arxiv(request.source)

    elif request.source_type == "youtube":
        documents = load_youtube(request.source)

    elif request.source_type == "sitemap":
        documents = load_sitemap(request.source)

    else:
        return {"error": "Unsupported source type"}

    # Next: Send documents to your RAG ingestion pipeline

    return {
        "message": "Source loaded successfully",
        "total_documents": len(documents)
    }

