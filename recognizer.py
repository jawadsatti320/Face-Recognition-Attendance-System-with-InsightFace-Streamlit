import insightface
import numpy as np
from database import load_all_persons, mark_attendance

class FaceRecognizer:
    def __init__(self, threshold=0.5):
        self.app = insightface.app.FaceAnalysis(
            name='buffalo_l',
            providers=['CPUExecutionProvider']
        )
        self.app.prepare(ctx_id=0, det_size=(640, 640))
        self.threshold = threshold

    def get_embedding(self, frame):
        faces = self.app.get(frame)
        return faces  # returns list of face objects with .embedding, .bbox, .age, .gender

    def recognize(self, frame):
        known = load_all_persons()
        faces = self.app.get(frame)
        results = []

        for face in faces:
            emb = face.embedding
            name = "Unknown"
            best_score = -1

            for person_name, known_emb in known.items():
                # Cosine similarity
                score = np.dot(emb, known_emb) / (
                    np.linalg.norm(emb) * np.linalg.norm(known_emb)
                )
                if score > best_score:
                    best_score = score
                    if score >= self.threshold:
                        name = person_name

            if name != "Unknown":
                mark_attendance(name)

            results.append({
                "name": name,
                "score": round(float(best_score), 3),
                "bbox": face.bbox.astype(int),
                "age": int(face.age),
                "gender": "M" if face.gender == 1 else "F"
            })

        return results