class RiskEngine:

    def score(self, builds, pods, logs, history):

        score = 0

        for b in builds.values():
            if b["status"] != "SUCCESS":
                score += 40

        if pods["unhealthy"]:
            score += len(pods["unhealthy"]) * 10

        if logs.get("errors"):
            score += 20

        failed_history = sum(1 for h in history if h["decision"] == "NO-GO")
        score += failed_history * 5

        return min(score, 100)