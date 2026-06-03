import cv2
import argparse
from recognizer import FaceRecognizer
from database import init_db, save_person

def register_from_webcam(name):
    recognizer = FaceRecognizer()
    cap = cv2.VideoCapture(0)
    print(f"'{name}' ko register kar rahe hain... 's' press karo capture karne ke liye")

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        cv2.putText(frame, f"Register: {name} | 's' = capture, 'q' = quit",
                    (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
        cv2.imshow("Register", frame)
        key = cv2.waitKey(1) & 0xFF

        if key == ord('s'):
            faces = recognizer.get_embedding(frame)
            if faces:
                save_person(name, faces[0].embedding)
                print(f"✅ '{name}' successfully register ho gaya!")
                break
            else:
                print("❌ Face detect nahi hua, dobara try karo")
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

def register_from_image(name, image_path):
    recognizer = FaceRecognizer()
    import cv2
    frame = cv2.imread(image_path)
    faces = recognizer.get_embedding(frame)
    if faces:
        save_person(name, faces[0].embedding)
        print(f"✅ '{name}' image se register ho gaya!")
    else:
        print("❌ Image mein face detect nahi hua")

if __name__ == "__main__":
    init_db()
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--image", default=None)
    args = parser.parse_args()

    if args.image:
        register_from_image(args.name, args.image)
    else:
        register_from_webcam(args.name)