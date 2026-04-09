import requests
from config.settings import LOG_API

class LogTool:

    def get_errors(self):
        try:
            r = requests.get(f"{LOG_API}/errors?limit=5")
            return r.json()
        except:
            return {"errors": []}