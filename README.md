# Hand Gesture-Controlled Virtual Mouse 🖱️🤖

A real-time Computer Vision project that allows users to control their computer cursor and perform mouse actions using hand gestures via a webcam.



## 🚀 How it Works
Using **MediaPipe** for hand tracking and **OpenCV** for image processing, the system detects specific finger landmarks. **PyAutoGUI** translates these coordinates into mouse movements and clicks.

### 🎮 Gestures
- **Move Cursor:** Move Index Finger
- **Left Click:** Pinch (Thumb + Index)
- **Right Click:** Pinch (Thumb + Middle)
- **Double Click:** Triple Pinch (Thumb + Index + Middle)
- **Drag & Drop:** Pinch and hold
- **Pause/Resume:** Use specific hand signals (Fist to pause, Palm to resume)

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** OpenCV, MediaPipe, PyAutoGUI, NumPy

## 🔧 Setup & Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/PranavDixit-25/hand-gesture-mouse.git](https://github.com/PranavDixit-25/hand-gesture-mouse.git)

2. Install dependencies:

Bash
pip install -r requirements.txt

3. Run the application:

Bash
python Drag_Drop.py

Connect with me on LinkedIn: www.linkedin.com/in/pranav-dixit-9ab7b7345