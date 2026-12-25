import cv2
from gesture_detector import GestureDetector

COLORS = {
    "forward": (0, 255, 0),
    "stop":    (0, 0, 255),
    "left":    (255, 200, 0),
    "right":   (255, 200, 0),
    "no_hand": (128, 128, 128),
}

def main():
    det = GestureDetector()
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("لم يتم العثور على كاميرا")
        return
    while True:
        ok, frame = cap.read()
        if not ok: break
        frame = cv2.flip(frame, 1)
        label, conf, lm = det.detect(frame)
        h, w, _ = frame.shape
        if lm is not None:
            for p in lm:
                cv2.circle(frame, (int(p.x*w), int(p.y*h)), 4, (0,255,255), -1)
        color = COLORS.get(label, (255,255,255))
        cv2.rectangle(frame, (10,10), (360,90), color, -1)
        cv2.putText(frame, f"{label.upper()} {conf:.2f}",
                    (20,65), cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0,0,0), 3)
        cv2.imshow("Gesture Live", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
