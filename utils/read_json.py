import json
import os

def load_json(file_name):
    path = os.path.join(os.path.dirname(__file__), "../data", file_name)
    with open(path, "r") as f:
        return json.load(f)
