import os
from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

load_dotenv()

PERSIST_DIR = "data/vector_db"


def get_embedding_model():

    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


def store_chunks(chunks):

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=get_embedding_model(),
        persist_directory=PERSIST_DIR
    )

    return vectorstore


def load_vectorstore():

    return Chroma(
        persist_directory=PERSIST_DIR,
        embedding_function=get_embedding_model()
    )
# import os

# from dotenv import load_dotenv

# from langchain_openai import OpenAIEmbeddings
# from langchain_chroma import Chroma

# load_dotenv()

# PERSIST_DIR = "data/vector_db"


# def get_embedding_model():

#     return OpenAIEmbeddings(
#         model="text-embedding-3-small",
#         api_key=os.getenv("OPENAI_API_KEY"),
#         base_url="https://openrouter.ai/api/v1"
#     )


# def store_chunks(chunks):

#     vectorstore = Chroma.from_documents(
#         documents=chunks,
#         embedding=get_embedding_model(),
#         persist_directory=PERSIST_DIR
#     )

#     return vectorstore


# def load_vectorstore():

#     return Chroma(
#         persist_directory=PERSIST_DIR,
#         embedding_function=get_embedding_model()
#     )