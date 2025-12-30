import cv2
import numpy as np
import insightface

class FaceExtractor:
    def __init__(self):
        self.app = insightface.app.FaceAnalysis(
            name="buffalo_l",
            providers=["CPUExecutionProvider"]
        )
        self.app.prepare(ctx_id=0, det_size=(640, 640))

    def extract(self, image_path):
        img = cv2.imread(image_path)
        if img is None:
            return []

        faces = self.app.get(img)
        results = []

        for face in faces:
            if face.det_score < 0.6:
                continue

            emb = face.embedding
            emb = emb / np.linalg.norm(emb)

            results.append({
                "embedding": emb,
                "bbox": face.bbox.tolist(),
                "score": float(face.det_score)
            })

        return results