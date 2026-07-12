"""
gesture_classifier.py
---------------------

"""

from __future__ import annotations
from typing import Literal

# Type alias for clarity
Gesture = Literal[
    "gas",
    "brake",
    "left",
    "right",
    "gas_left",
    "gas_right",
    "neutral",
]


_FINGERS_REQUIRED = 4
# -------------------------------
# Motion Detection
# -------------------------------

def classify(hand_landmarks) -> Gesture:
   
    if hand_landmarks is None:
        return "neutral"

    
    lm = hand_landmarks 
  
  
    finger_pairs = [
        (8,  6),   
        (12, 10),  
        (16, 14),  
        (20, 18),  
    ]

    extended_count = 0
    curled_count = 0

    for tip_idx, pip_idx in finger_pairs:
        tip_y = lm[tip_idx].y
        pip_y = lm[pip_idx].y

       
        CURL_TOLERANCE = 0.0  

        if tip_y < pip_y - CURL_TOLERANCE:
            extended_count += 1
        elif tip_y > pip_y + CURL_TOLERANCE:
            curled_count += 1
       

    # ------------------------------------------------------------------
    # Decision logic
    # ------------------------------------------------------------------
        wrist_x = lm[0].x

    if extended_count >= _FINGERS_REQUIRED:
        if wrist_x < 0.35:
            return "gas_left"
        elif wrist_x > 0.65:
            return "gas_right"
        return "gas"

    if curled_count >= _FINGERS_REQUIRED:
        return "brake"

    if wrist_x < 0.35:
        return "left"

    if wrist_x > 0.65:
        return "right"

    return "neutral"

# ------------------------------------------------------------------
# Gesture smoother
# ------------------------------------------------------------------

class GestureSmoother:

    def __init__(self, threshold: int = 4):
        self.threshold = threshold
        self._candidate: Gesture = "neutral"
        self._count: int = 0
        self.active: Gesture = "neutral"   # the last committed gesture

    def update(self, raw: Gesture) -> Gesture:
       
        if raw == self._candidate:
            self._count += 1
        else:
          
            self._candidate = raw
            self._count = 1

        if self._count >= self.threshold:
            self.active = self._candidate

        return self.active
