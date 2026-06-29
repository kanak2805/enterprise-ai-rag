from app.services.rag.rag_chat import (
    rag_answer
)

response = rag_answer(
    "Who is the CEO of Microsoft?"
)

print("\nANSWER\n")

print(
    response["answer"]
)

print("\nSOURCES\n")

for source in response["citations"]:

    print(source)
# from app.services.rag.rag_chat import ask_rag

# answer, citations = ask_rag(
#     "What are electrode dimensions?"
# )

# print("\nANSWER\n")
# print(answer)

# print("\nCITATIONS\n")
# print(citations)