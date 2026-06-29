import os
import time
import uuid

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from app.database import save_query
from app.services.retrieval.hybrid_search import hybrid_search
from app.services.retrieval.reranker import rerank
from app.services.rag.prompt import RAG_SYSTEM_PROMPT

load_dotenv(override=True)

llm = ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "enterprise-ai-rag",
    },
    temperature=0,
)


# ---------------------------------------------------------
# BUILD CONTEXT
# ---------------------------------------------------------

def build_context(docs):
    return "\n\n".join(
        f"""
SOURCE {i+1}
FILE: {doc.metadata.get("source", "unknown")}
PAGE: {doc.metadata.get("page", "-")}

CONTENT:
{doc.page_content}
"""
        for i, doc in enumerate(docs)
    )


# ---------------------------------------------------------
# BUILD CITATIONS
# ---------------------------------------------------------

def build_citations(docs):

    citations = []
    seen = set()

    for doc in docs:

        file_name = doc.metadata.get(
            "source",
            "Unknown"
        ).split("/")[-1]

        page = doc.metadata.get(
            "page",
            0
        )

        key = (file_name, page)

        if key not in seen:
            seen.add(key)

            citations.append(
                {
                    "file": file_name,
                    "page": page,
                }
            )

    return citations


# ---------------------------------------------------------
# COST
# ---------------------------------------------------------

def get_cost(response):

    usage = response.response_metadata.get(
        "token_usage",
        {}
    )

    return usage.get(
        "cost",
        0
    )


# ---------------------------------------------------------
# COMMON RESPONSE STATUS
# ---------------------------------------------------------

def evaluate_response(response_text, docs):

    citations = build_citations(docs)

    unknown = (
        "i don't know based on provided documents"
        in response_text.lower()
    )

    if unknown:

        citations = []

        return {
            "citations": citations,
            "success": 0,
            "has_citation": 0,
        }

    return {
        "citations": citations,
        "success": 1,
        "has_citation": 1 if citations else 0,
    }


# ---------------------------------------------------------
# MAIN RAG
# ---------------------------------------------------------

def ask_rag(question):

    request_id = str(uuid.uuid4())

    start = time.time()

    try:

        candidates = hybrid_search(question)

        docs = rerank(
            question,
            candidates,
            top_k=5
        )

        context = build_context(docs)

        prompt = f"""
{RAG_SYSTEM_PROMPT}

CONTEXT:
{context}

QUESTION:
{question}

IMPORTANT:
- Cite sources whenever possible.
- If the answer cannot be found, respond ONLY with:
"I don't know based on provided documents"
"""

        response = llm.invoke(prompt)

        latency = time.time() - start

        cost = get_cost(response)

        result = evaluate_response(
            response.content,
            docs
        )

        save_query(
            request_id=request_id,
            question=question,
            answer=response.content,
            latency=latency,
            cost=cost,
            has_citation=result["has_citation"],
            num_citations=len(result["citations"]),
            success=result["success"],
        )

        return response.content, result["citations"]

    except Exception as e:

        latency = time.time() - start

        save_query(
            request_id=request_id,
            question=question,
            answer=str(e),
            latency=latency,
            cost=0,
            has_citation=0,
            num_citations=0,
            success=0,
        )

        raise


# ---------------------------------------------------------
# RAG EVALUATION
# ---------------------------------------------------------

def ask_rag_eval(question):

    request_id = str(uuid.uuid4())

    start = time.time()

    try:

        candidates = hybrid_search(question)

        docs = rerank(
            question,
            candidates,
            top_k=5
        )

        context = build_context(docs)

        prompt = f"""
You are a strict RAG assistant.

RULES:

- Answer ONLY using provided context.
- If context is insufficient, respond EXACTLY:

"I don't know based on provided documents"

- Do NOT use external knowledge.

CONTEXT:
{context}

QUESTION:
{question}
"""

        response = llm.invoke(prompt)

        latency = time.time() - start

        cost = get_cost(response)

        result = evaluate_response(
            response.content,
            docs
        )

        save_query(
            request_id=request_id,
            question=question,
            answer=response.content,
            latency=latency,
            cost=cost,
            has_citation=result["has_citation"],
            num_citations=len(result["citations"]),
            success=result["success"],
        )

        retrieved_contexts = [

            {
                "text": doc.page_content,
                "source": doc.metadata.get(
                    "source",
                    "unknown"
                ),
                "page": doc.metadata.get(
                    "page",
                    "-"
                ),
            }

            for doc in docs

        ]

        return response.content, retrieved_contexts

    except Exception as e:

        latency = time.time() - start

        save_query(
            request_id=request_id,
            question=question,
            answer=str(e),
            latency=latency,
            cost=0,
            has_citation=0,
            num_citations=0,
            success=0,
        )

        raise


# ---------------------------------------------------------
# API RESPONSE
# ---------------------------------------------------------

def rag_answer(question):

    answer, citations = ask_rag(question)

    return {
        "answer": answer,
        "citations": citations,
    }
# import os

# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI

# from app.services.retrieval.hybrid_search import hybrid_search
# from app.services.retrieval.reranker import rerank
# from app.services.rag.prompt import RAG_SYSTEM_PROMPT

# load_dotenv()

# llm = ChatOpenAI(
#     model="openai/gpt-4o-mini",
#     api_key=os.getenv("OPENAI_API_KEY"),
#     base_url="https://openrouter.ai/api/v1",
#     temperature=0
# )


# def ask_rag(question):

#     candidates = hybrid_search(question)

#     docs = rerank(
#         question,
#         candidates,
#         top_k=5
#     )

#     context = ""

#     for i, doc in enumerate(docs):

#         context += (
#             f"\n\n[Source {i+1}]\n"
#             f"{doc.page_content}"
#         )

#     prompt = f"""
# {RAG_SYSTEM_PROMPT}

# Context:

# {context}

# Question:
# {question}
# """

#     response = llm.invoke(prompt)

#     # Build source citations
#     unique_sources = []
#     seen = set()

#     for doc in docs:

#         file_name = doc.metadata.get(
#             "source",
#             "Unknown"
#         ).split("/")[-1]

#         page = doc.metadata.get(
#             "page",
#             0
#         )

#         key = (file_name, page)

#         if key not in seen:

#             seen.add(key)

#             unique_sources.append(
#                 {
#                     "file": file_name,
#                     "page": page
#                 }
#             )

#     return (
#         response.content,
#         unique_sources
#     )


# # Backward compatibility for old tests
# def rag_answer(question):

#     answer, citations = ask_rag(question)

#     return {
#         "answer": answer,
#         "citations": citations
#     }