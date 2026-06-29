from app.services.evaluation.ragas_eval import (
    run_ragas
)

result = run_ragas()

faithfulness_score = result["faithfulness"]

if faithfulness_score < 0.80:

    raise Exception(
        f"Faithfulness too low: {faithfulness_score}"
    )

print("Evaluation Passed")