import numpy as np
from person_store import PersonStore

SIMILARITY_THRESHOLD = 0.55

class IncrementalFaceClusterer:
    def __init__(self):
        self.store = PersonStore()

    def cosine_distance(self, a, b):
        return 1 - np.dot(a, b)

    def match(self, embedding):
        best_pid = None
        best_dist = 1.0

        for pid, data in self.store.persons.items():
            dist = self.cosine_distance(embedding, data["centroid"])
            if dist < best_dist:
                best_dist = dist
                best_pid = pid

        if best_pid and best_dist <= SIMILARITY_THRESHOLD:
            self.store.update_person(best_pid, embedding)
            return best_pid, best_dist

        pid = self.store.create_person(embedding)
        return pid, None

    def save(self):
        self.store.save()