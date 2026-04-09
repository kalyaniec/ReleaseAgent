import requests
from config.settings import KUBE_API, NAMESPACE

class KubeTool:

    def get_pods(self):
        url = f"{KUBE_API}/api/v1/namespaces/{NAMESPACE}/pods"
        r = requests.get(url, verify=False)
        r.raise_for_status()
        return r.json().get("items", [])

    def analyze(self):
        pods = self.get_pods()

        unhealthy = []

        for p in pods:
            name = p.get("metadata", {}).get("name")
            status = p.get("status", {}).get("phase")

            if status != "Running":
                unhealthy.append(name)

        return {
            "total": len(pods),
            "unhealthy": unhealthy
        }