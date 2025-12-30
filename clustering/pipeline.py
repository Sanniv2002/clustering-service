import logging
from collections import defaultdict
from face_extractor import FaceExtractor
from incremental_clusterer import IncrementalFaceClusterer

logging.basicConfig(level=logging.INFO)

def process_images(image_paths):
    extractor = FaceExtractor()
    clusterer = IncrementalFaceClusterer()

    person_map = defaultdict(list)

    for img in image_paths:
        faces = extractor.extract(img)
        logging.info("%s → %d face(s)", img, len(faces))

        for face in faces:
            pid, dist = clusterer.match(face["embedding"])

            person_map[pid].append({
                "image": img,
                "bbox": face["bbox"],
                "score": face["score"]
            })

            if dist is None:
                logging.info("Created %s", pid)
            else:
                logging.info("Matched %s (dist=%.3f)", pid, dist)

    clusterer.save()
    return dict(person_map)