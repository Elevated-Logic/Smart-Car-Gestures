import cv2, serial, time, argparse
from gesture_detector import GestureDetector

CMD = {"forward": "F", "stop": "S", "left": "L", "right": "R", "no_hand": "N"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM3")
    ap.add_argument("--baud", type=int, default=9600)
    args = ap.parse_args()

    arduino = serial.Serial(args.port, args.baud, timeout=1)
    time.sleep(2)
    det = GestureDetector()
    cap = cv2.VideoCapture(0)
    last, stable = None, 0
    STABLE = 5

    while True:
        ok, frame = cap.read()
        if not ok: break
        frame = cv2.flip(frame, 1)
        label, conf, lm = det.detect(frame)
        if label == last:
            stable += 1
        else:
            last, stable = label, 1
        if stable == STABLE:
            arduino.write(CMD[label].encode())
            print(f"→ {CMD[label]} ({label})")
        cv2.putText(frame, f"{label} ({conf:.2f})", (10,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
        cv2.imshow("Arduino Bridge", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    cap.release()
    arduino.close()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
