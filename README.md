# 🚗 Gesture-Controlled Driving System

A real-time **AI-powered gesture-controlled driving system** built using **Python**, **OpenCV**, **MediaPipe**, and **PyDirectInput**. The application uses a webcam to detect hand gestures and converts them into keyboard inputs, allowing users to control a driving game with natural hand movements.

## ✨ Features

- 🖐️ Real-time hand tracking using MediaPipe
- 🚀 Open Palm → Accelerate
- ✊ Closed Fist → Brake / Reverse
- ⬅️ Move Hand Left → Turn Left
- ➡️ Move Hand Right → Turn Right
- 🎮 Direct keyboard control using PyDirectInput
- 📷 Live webcam processing
- 🧠 Gesture smoothing for stable controls
- 📊 Real-time FPS and gesture visualization
- ⚡ Low-latency response for smooth gameplay

---

## 🛠️ Technologies Used

- Python 3
- OpenCV
- MediaPipe Tasks API
- PyDirectInput
- PyGetWindow

---

## 📂 Project Structure

```
Gesture-Controlled-Driving/
│
├── main.py
├── hand_tracker.py
├── gesture_classifier.py
├── input_controller.py
├── find_camera.py
├── test_input.py
├── hand_landmarker.task
├── requirements.txt
└── README.md
```

---

## ⚙️ How It Works

1. Captures live video from the webcam.
2. Detects hand landmarks using MediaPipe.
3. Classifies the detected hand gesture.
4. Applies gesture smoothing to improve stability.
5. Converts gestures into keyboard events.
6. Sends inputs directly to the driving game using PyDirectInput.

---

## 🎮 Gesture Controls

| Hand Gesture | Action |
|--------------|--------|
| 🖐️ Open Palm | Accelerate |
| ✊ Closed Fist | Brake / Reverse |
| ⬅️ Hand Left | Turn Left |
| ➡️ Hand Right | Turn Right |
| ✋ No Hand | Release All Keys |

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Gesture-Controlled-Driving.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

## 📸 Demo

Add screenshots, gameplay images, or a demo GIF here.

```
assets/demo.gif
```

---

## 💡 Future Improvements

- Steering based on palm rotation
- Support for multiple driving games
- Configurable gesture sensitivity
- Custom gesture training
- YOLO-based hand detection
- Performance optimization

---

## 📜 License

This project is licensed for educational and learning purposes.

---

## 👨‍💻 Author

**Sarthak Pandey**

B.Tech Computer Science Engineering

Interested in Artificial Intelligence, Computer Vision, Python Development, and Human-Computer Interaction.

⭐ If you found this project useful, consider starring the repository!
