"""Analytics tracking module."""

import json
from datetime import datetime

class Analytics:
    def __init__(self, path='analytics.json'):
        self.path = path
        self.data = {"requests": [], "predictions": []}
        try:
            with open(path) as f:
                self.data = json.load(f)
        except: pass

    def log_request(self, endpoint):
        self.data["requests"].append({"time": datetime.now().isoformat(), "endpoint": endpoint})

    def log_prediction(self, crop, conf):
        self.data["predictions"].append({"time": datetime.now().isoformat(), "crop": crop, "conf": conf})

    def save(self):
        with open(self.path, 'w') as f:
            json.dump(self.data, f)