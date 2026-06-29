from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from pydantic import BaseModel

import shutil

from app.chatbot import ask

from app.services.ingestion.pipeline import (
    run_ingestion_pipeline
)

router = APIRouter()


class ChatRequest(BaseModel):

    question: str


@router.post("/chat")
def chat(req: ChatRequest):

    return ask(
        req.question
    )


@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    path = (
        f"data/raw_docs/{file.filename}"
    )

    with open(
        path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )

    run_ingestion_pipeline()

    return {

        "status": "success",

        "file": file.filename
    }