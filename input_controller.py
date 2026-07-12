"""
input_controller.py
-------------------

"""

from __future__ import annotations
from typing import Literal
import pydirectinput
import pygetwindow as gw

# Type alias (mirrors gesture_classifier.Gesture)
Gesture = Literal[
    "gas",
    "brake",
    "left",
    "right",
    "gas_left",
    "gas_right",
    "neutral",
]

# Mapping from gesture name to the key that should be held.
GESTURE_KEY_MAP = {
    "gas": {"up"},
    "brake": {"down"},
    "left": {"left"},
    "right": {"right"},
    "gas_left": {"up", "left"},
    "gas_right": {"up", "right"},
    "neutral": set(),
}


class InputController:
    

    def __init__(self):
        # Track which key (if any) is currently held down.
        self._held_keys = set()

        # pydirectinput adds a 0.1 s pause after every call by default.
        # That pause would cap us at ~10 FPS, so we disable it.
        pydirectinput.PAUSE = 0.0

        print("[DEBUG] InputController initialised")

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def apply(self, gesture: Gesture) -> None:

        print(f"[DEBUG] apply() called | gesture={gesture}")

        desired_keys = GESTURE_KEY_MAP.get(gesture, set())

        keys_to_release = self._held_keys - desired_keys
        keys_to_press = desired_keys - self._held_keys

        for key in keys_to_release:
            pydirectinput.keyUp(key)
            print(f"[DEBUG] keyUp('{key}')")

        for key in keys_to_press:
            try:
                active = gw.getActiveWindow()
                title = active.title if active else "NONE"
            except Exception:
                title = "UNKNOWN"

            print(f"[DEBUG] Active Window: {title}")

            pydirectinput.keyDown(key)
            print(f"[DEBUG] keyDown('{key}')")

        self._held_keys = desired_keys.copy()

    def release_all(self):
        for key in self._held_keys:
            pydirectinput.keyUp(key)
        self._held_keys.clear()

    @property
    def held_keys(self):
        return self._held_keys