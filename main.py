import cv2
import time
from recognizer import FaceRecognizer
from database import init_db

def run():
    init_db()
    recognizer = FaceRecognizer()
    cap = cv2.VideoCapture(0)
    prev_time = time.time()
    print("Attendance system chal raha hai... 'q' band karne ke liye")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = recognizer.recognize(frame)

        for r in results:
            x1, y1, x2, y2 = r["bbox"]
            name = r["name"]
            score = r["score"]
            color = (0, 200, 100) if name != "Unknown" else (0, 0, 220)

            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            label = f"{name} ({score:.2f}) | {r['age']}y {r['gender']}"
            cv2.putText(frame, label, (x1, y1 - 8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 1)

        # FPS
        fps = 1 / (time.time() - prev_time + 1e-6)
        prev_time = time.time()
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        cv2.imshow("Face Attendance System", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    run()