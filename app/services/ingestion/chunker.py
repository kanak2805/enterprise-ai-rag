import uuid

from langchain.text_splitter import (
    RecursiveCharacterTextSplitter
)


def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(
        documents
    )

    for chunk in chunks:

        # Unique Chunk ID
        chunk.metadata["chunk_id"] = str(
            uuid.uuid4()
        )

        # Source File
        chunk.metadata["source"] = (
            chunk.metadata.get(
                "source",
                "Unknown"
            )
        )

        # Human-friendly page numbering
        chunk.metadata["page"] = (
            chunk.metadata.get(
                "page",
                0
            ) + 1
        )

    return chunks