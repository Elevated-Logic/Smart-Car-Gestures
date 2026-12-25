import cv2, numpy as np, mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

class GestureDetector:
    def __init__(self, task_path="hand_landmarker.task"):
        self.detector = vision.HandLandmarker.create_from_options(
            vision.HandLandmarkerOptions(
                base_options=python.BaseOptions(model_asset_path=task_path),
                num_hands=1,
                min_hand_detection_confidence=0.4,
                min_hand_presence_confidence=0.4,
            )
        )

    def extract(self, img_bgr):
        rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
        res = self.detector.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb))
        if not res.hand_landmarks:
            return None, None
        lm = res.hand_landmarks[0]
        pts = np.array([[p.x, p.y, p.z] for p in lm], dtype=np.float32)
        pts[:, :2] -= pts[0, :2]
        pts[:, :2] /= (np.linalg.norm(pts[9, :2]) + 1e-6)
        return pts, lm

    @staticmethod
    def _ext(pts, t, p):
        return np.linalg.norm(pts[t, :2]) > np.linalg.norm(pts[p, :2]) * 1.15

    def classify(self, pts):
        if pts is None:
            return "no_hand", 1.0
        tips = [(8,6),(12,10),(16,14),(20,18)]
        n = sum(self._ext(pts, t, p) for t, p in tips)
        if n >= 4:
            return "stop", 1.0
        if self._ext(pts, 8, 6) and sum(self._ext(pts, t, p) for t, p in tips[1:]) == 0:
            v = pts[8, :2] - pts[0, :2]
            ang = np.degrees(np.arctan2(-v[1], v[0]))
            if 55 <= ang <= 125: return "forward", 1.0
            if ang > 125:        return "left", 1.0
            return "right", 1.0
        if n == 0:
            return "forward", 1.0
        return "no_hand", 1.0

    def detect(self, img_bgr):
        pts, lm = self.extract(img_bgr)
        label, conf = self.classify(pts)
        return label, conf, lm
