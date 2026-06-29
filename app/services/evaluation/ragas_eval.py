import os
os.environ["DISABLE_VERTEXAI"] = "true"

import json
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall
)

from ragas.llms import LangchainLLMWrapper
from langchain_openai import ChatOpenAI

from app.services.rag.rag_chat import ask_rag
from app.services.rag.rag_chat import ask_rag_eval
from app.services.evaluation.cache import (
    load_cache,
    save_cache,
    hash_question
)

DATA_PATH = "data/evaluation/golden_dataset.json"
CACHE = load_cache()


# -----------------------
# Load dataset
# -----------------------
def load_dataset():
    with open(DATA_PATH, "r") as f:
        return json.load(f)


# -----------------------
# Build dataset with caching
# -----------------------
def build_eval_dataset():

    rows = load_dataset()

    questions, answers, contexts, ground_truths = [], [], [], []

    for row in rows:

        q = row["question"]
        gt = row["ground_truth"]

        q_hash = hash_question(q)

        # ---------------- CACHE HIT ----------------
        if q_hash in CACHE:
            cached = CACHE[q_hash]
            answer = cached["answer"]
            sources = cached["sources"]

        # ---------------- CACHE MISS ----------------
        else:
            # answer, sources = ask_rag(q)
            answer, sources = ask_rag_eval(q)

            CACHE[q_hash] = {
                "question": q,
                "answer": answer,
                "sources": sources
            }

        questions.append(q)
        answers.append(answer)

        # ✅ FIX: RAGAS expects real text contexts
        contexts.append(
    [
        src["text"]
        for src in sources
    ]
)

        ground_truths.append(gt)

    save_cache(CACHE)

    return Dataset.from_dict({
        "question": questions,
        "answer": answers,
        "contexts": contexts,
        "ground_truth": ground_truths
    })


# -----------------------
# Run evaluation
# -----------------------
def run_ragas():

    # ✅ FIX: correct OpenRouter config
    llm = LangchainLLMWrapper(
    ChatOpenAI(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://openrouter.ai/api/v1",
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "enterprise-ai-rag"
    },
    temperature=0
)
)

    dataset = build_eval_dataset()
    print("\n===== DATASET SAMPLE =====\n")

    print("QUESTION:")
    print(dataset[0]["question"])

    print("\nANSWER:")
    print(dataset[0]["answer"])

    print("\nFIRST CONTEXT:")
    print(dataset[0]["contexts"][0][:500])

    print("\n==========================\n")

    result = evaluate(
        dataset,
        metrics=[
            faithfulness,
            answer_relevancy,
            context_precision,
            context_recall
        ],
        llm=llm
    )

    report = {
        "metrics": result,
        "dataset_size": len(dataset)
    }

    # ✅ FIX: proper JSON output
    with open("data/evaluation/ragas_report.json", "w") as f:
        json.dump(report, f, indent=2, default=str)

    print("\n===== RAGAS PRODUCTION REPORT =====\n")
    print(report)

    metrics = result

    if metrics["faithfulness"] < 0.80:
        raise Exception(
            f"Faithfulness below threshold: {metrics['faithfulness']}"
        )

    if metrics["answer_relevancy"] < 0.70:
        raise Exception(
            f"Answer relevancy below threshold: {metrics['answer_relevancy']}"
        )

    print("\n✅ Evaluation Passed")

    return report


if __name__ == "__main__":
    run_ragas()