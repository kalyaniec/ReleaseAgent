from config.settings import JENKINS_URL, JENKINS_USER, JENKINS_TOKEN
from utils.http_client import get

class JenkinsTool:

    def get_build(self, job):
        url = f"{JENKINS_URL}/job/{job}/lastBuild/api/json"
        data = get(url, auth=(JENKINS_USER, JENKINS_TOKEN))

        return {
            "job": job,
            "status": data.get("result"),
            "build": data.get("number")
        }