class CitationTracker:
    """Tracks citation coverage across RAG responses."""

    def __init__(self):
        self.total_requests = 0
        self.answers_with_citations = 0

        # Debug
        print(f"CitationTracker initialized: {id(self)}")

    def record(self, citations):
        """Record whether a response contained citations."""

        self.total_requests += 1

        if citations and len(citations) > 0:
            self.answers_with_citations += 1

        # Debug
        print(
            f"[CitationTracker] Requests={self.total_requests}, "
            f"With Citations={self.answers_with_citations}"
        )

    def get_metrics(self):
        """Return citation coverage statistics."""

        if self.total_requests == 0:
            return {
                "requests": 0,
                "answers_with_citations": 0,
                "citation_coverage": 0.0,
            }

        return {
            "requests": self.total_requests,
            "answers_with_citations": self.answers_with_citations,
            "citation_coverage": round(
                (self.answers_with_citations / self.total_requests) * 100,
                2,
            ),
        }

    def reset(self):
        """Reset all metrics."""

        self.total_requests = 0
        self.answers_with_citations = 0


# Singleton instance
citation_tracker = CitationTracker()