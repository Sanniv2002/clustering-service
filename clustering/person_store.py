import os
import json
import uuid
import numpy as np

STORE_PATH = "person_store.json"

class PersonStore:
    def __init__(self):
        self.persons = {}
        self._load()

    def _load(self):
        if not os.path.exists(STORE_PATH):
            return

        with open(STORE_PATH, "r") as f:
            raw = json.load(f)

        for pid, data in raw.items():
            self.persons[pid] = {
                "centroid": np.array(data["centroid"]),
                "samples": data["samples"]
            }

    def save(self):
        serializable = {
            pid: {
                "centroid": v["centroid"].tolist(),
                "samples": v["samples"]
            }
            for pid, v in self.persons.items()
        }

        with open(STORE_PATH, "w") as f:
            json.dump(serializable, f, indent=2)

    def create_person(self, embedding):
        pid = f"person_{uuid.uuid4().hex[:8]}"
        self.persons[pid] = {
            "centroid": embedding,
            "samples": 1
        }
        return pid

    def update_person(self, pid, embedding):
        p = self.persons[pid]
        n = p["samples"]

        new_centroid = (p["centroid"] * n + embedding) / (n + 1)
        new_centroid /= np.linalg.norm(new_centroid)

        p["centroid"] = new_centroid
        p["samples"] += 1