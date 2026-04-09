import json
from datetime import datetime

FILE = "data/release_memory.json"


class MemoryStore:

    def load(self):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except:
            return []

    def save(self, data):
        with open(FILE, "w") as f:
            json.dump(data, f, indent=2)

    def add(self, record):
        data = self.load()
        data.append(record)
        self.save(data)

    def last(self, n=5):
        return self.load()[-n:]