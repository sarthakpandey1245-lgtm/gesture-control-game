"""
hand_tracker.py
---------------

"""

import os
import time

import cv2
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision as mp_vision

HAND_CONNECTIONS: list[tuple[int, int]] = [
    # Thumb
    (0, 1), (1, 2), (2, 3), (3, 4),
    # Index finger
    (0, 5), (5, 6), (6, 7), (7, 8),
    # Middle finger
    (5, 9), (9, 10), (10, 11), (11, 12),
    # Ring finger
    (9, 13), (13, 14), (14, 15), (15, 16),
    # Pinky
    (13, 17), (17, 18), (18, 19), (19, 20),
    # Palm base
    (0, 17),
]

# Colours for the drawn skeleton (BGR)
_LANDMARK_COLOUR    = (0, 255, 128)   # green dots
_CONNECTION_COLOUR  = (255, 255, 255) # white lines
_LANDMARK_RADIUS    = 4
_CONNECTION_THICKNESS = 2

# Default path to the downloaded .task model file.
_DEFAULT_MODEL_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "hand_landmarker.task",
)


def _draw_landmarks(frame, landmarks) -> None:
    """
    Draw the 21 hand landmarks and their connecting bones onto *frame* in-place.

    Parameters
    ----------
    frame : np.ndarray
        BGR image (modified in-place).
    landmarks : list[NormalizedLandmark]
        21-element list returned by HandLandmarker.
    """
    h, w = frame.shape[:2]

    # Convert normalised [0,1] coords → pixel coords once.
    pts = [(int(lm.x * w), int(lm.y * h)) for lm in landmarks]

    # Draw connections (bones) first so dots appear on top.
    for a, b in HAND_CONNECTIONS:
        cv2.line(frame, pts[a], pts[b], _CONNECTION_COLOUR, _CONNECTION_THICKNESS, cv2.LINE_AA)

    # Draw landmark dots.
    for px, py in pts:
        cv2.circle(frame, (px, py), _LANDMARK_RADIUS, _LANDMARK_COLOUR, -1, cv2.LINE_AA)


class HandTracker:


    def __init__(
        self,
        camera_index: int = 0,
        model_path: str = _DEFAULT_MODEL_PATH,
        max_num_hands=1,
        detection_confidence: float = 0.7,
        tracking_confidence: float = 0.5,
        presence_confidence: float = 0.5,
    ):
       
        if not os.path.isfile(model_path):
            raise FileNotFoundError(
                f"Model file not found: {model_path}\n"
                "Download it with:\n"
                "  Invoke-WebRequest -Uri https://storage.googleapis.com/mediapipe-models/"
                "hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task "
                "-OutFile hand_landmarker.task"
            )

        # ── Build the HandLandmarker (Tasks API) ─────────────────────────────
        base_options = mp_python.BaseOptions(model_asset_path=model_path)

        # VIDEO mode: the landmarker uses temporal smoothing across frames,
        # which gives steadier landmarks than IMAGE mode on a live feed.
        options = mp_vision.HandLandmarkerOptions(
            base_options=base_options,
            running_mode=mp_vision.RunningMode.VIDEO,
            num_hands=max_num_hands,
            min_hand_detection_confidence=detection_confidence,
            min_hand_presence_confidence=presence_confidence,
            min_tracking_confidence=tracking_confidence,
        )

        self._landmarker = mp_vision.HandLandmarker.create_from_options(options)

    
        self.cap = cv2.VideoCapture(camera_index)
        if not self.cap.isOpened():
            raise RuntimeError(
                f"Could not open webcam at index {camera_index}.\n"
                "Run  python find_camera.py  to list working camera indices,\n"
                "then set CAMERA_INDEX in main.py to the correct value."
            )

      
        _warmed_up = False
        for _ in range(5):
            ok, _ = self.cap.read()
            if ok:
                _warmed_up = True
                break
        if not _warmed_up:
            self.cap.release()
            raise RuntimeError(
                f"Webcam at index {camera_index} opened but returned no frames.\n"
                "Run  python find_camera.py  to verify which index is working."
            )

  
        self._start_time_ms = int(time.time() * 1000)

    # ──────────────────────────────────────────────────────────────────────────
    # Public API
    # ──────────────────────────────────────────────────────────────────────────

    def get_frame_and_hands(self):

        success, frame = self.cap.read()
        if not success or frame is None:
            return None, []

        # Mirror the image so it feels like looking in a mirror.
        frame = cv2.flip(frame, 1)

        # Build a monotonically increasing timestamp (ms) for VIDEO mode.
        timestamp_ms = int(time.time() * 1000) - self._start_time_ms

        # Convert BGR → RGB for MediaPipe.
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Wrap in a MediaPipe Image object.
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        # Run detection for this video frame.
        result = self._landmarker.detect_for_video(mp_image, timestamp_ms)

        # result.hand_landmarks : list[list[NormalizedLandmark]]
        hand_list = result.hand_landmarks  # may be empty

        # Draw skeleton on the debug frame.
        for landmarks in hand_list:
            _draw_landmarks(frame, landmarks)

        return frame, hand_list

    def release(self) -> None:
  
        self.cap.release()
        self._landmarker.close()


# ── Standalone smoke-test ─────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Standalone HandTracker test — press 'q' to quit.\n")
    tracker = HandTracker()
    print("HandTracker initialised OK.\n")

    while True:
        frame, hands = tracker.get_frame_and_hands()
        if frame is None:
            print("Camera read failed.")
            break

        # Print landmark counts to the terminal.
        if hands:
            counts = [len(h) for h in hands]
            print(f"Hands detected: {len(hands)}  |  Landmarks per hand: {counts}", end="\r")
        else:
            print("No hands detected.                          ", end="\r")

        cv2.imshow("HandTracker – standalone test", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            print("\nQuitting.")
            break

    tracker.release()
    cv2.destroyAllWindows()
