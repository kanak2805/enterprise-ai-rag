import time

from app.services.rag.rag_chat import (
    ask_rag
)

from app.database import save_query


def ask(question):

    start = time.time()

    answer, sources = ask_rag(
        question
    )

    latency = (
        time.time() - start
    )

    try:

        save_query(
            question,
            answer,
            latency
        )

    except Exception:

        pass

    return {

        "answer": answer,

        "sources": sources,

        "latency": round(
            latency,
            2
        )
    }