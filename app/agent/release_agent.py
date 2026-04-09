from tools.jenkins_tool import JenkinsTool
from tools.kube_tool import KubeTool
from tools.log_tool import LogTool

from agent.planner import plan
from agent.risk_engine import RiskEngine
from agent.decision_engine import decide

from memory.memory_store import MemoryStore
from config.settings import PIPELINES
from datetime import datetime


class ReleaseAgent:

    def __init__(self):
        self.jenkins = JenkinsTool()
        self.kube = KubeTool()
        self.logs = LogTool()
        self.memory = MemoryStore()
        self.risk = RiskEngine()

    def run(self):

        history = self.memory.last()

        steps = plan()
        results = {}

        # TOOL EXECUTION
        for step in steps:

            if step == "builds":
                results["builds"] = {
                    k: self.jenkins.get_build(v)
                    for k, v in PIPELINES.items()
                }

            if step == "kubernetes":
                results["pods"] = self.kube.analyze()

            if step == "logs":
                results["logs"] = self.logs.get_errors()

        # RISK
        risk_score = self.risk.score(
            results["builds"],
            results["pods"],
            results["logs"],
            history
        )

        # DECISION
        decision = decide(risk_score)

        # MEMORY STORE
        self.memory.add({
            "time": str(datetime.now()),
            "risk": risk_score,
            "decision": decision
        })

        return {
            "decision": decision,
            "risk": risk_score,
            "builds": results["builds"],
            "pods": results["pods"],
            "logs": results["logs"]
        }