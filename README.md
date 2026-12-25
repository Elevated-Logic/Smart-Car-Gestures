# Smart-Car-Gestures
# Smart Car Gesture Control

## Requirements
- Python 3.12 (or 3.13)
- Webcam

## Setup

1. Clone the repo or download ZIP:
   git clone https://github.com/Elevated-Logic/Smart-Car-Gestures.git
   cd Smart-Car-Gestures

2. Install dependencies (use py -3.12 to avoid version conflicts):
   py -3.12 -m pip install -r requirements.txt

3. Verify installation:
   py -3.12 -c "import cv2, mediapipe; print('OK')"

4. Run live test:
   py -3.12 live_test.py

5. Press 'q' to quit.

## Arduino Integration

1. Upload arduino_receiver.ino to Arduino via Arduino IDE.
2. Run:
   py -3.12 arduino_bridge.py --port COM3
   (Replace COM3 with your actual port)
