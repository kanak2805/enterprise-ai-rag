from dataclasses import dataclass


@dataclass
class CostRecord:
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int
    cost: float


class CostTracker:

    def __init__(self):
        self.requests = []

    def record(self, prompt_tokens, completion_tokens, cost):

        self.requests.append(
            CostRecord(
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=prompt_tokens + completion_tokens,
                cost=cost,
            )
        )

    def get_metrics(self):

        if not self.requests:
            return {
                "requests": 0,
                "total_cost": 0,
                "average_cost": 0,
                "total_tokens": 0,
            }

        total_cost = sum(r.cost for r in self.requests)
        total_tokens = sum(r.total_tokens for r in self.requests)

        return {
            "requests": len(self.requests),
            "total_cost": round(total_cost, 6),
            "average_cost": round(total_cost / len(self.requests), 6),
            "total_tokens": total_tokens,
        }


cost_tracker = CostTracker()