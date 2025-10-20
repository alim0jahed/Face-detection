
# Face Detection using OpenCV and Haar Cascade

This project demonstrates real-time face detection using **Python**, **OpenCV**, and OpenCV's built-in **Haar Cascade Classifier**.
The program captures video from a webcam, detects faces in each frame, and highlights them with bounding boxes. 
--- 
## 🚀 Features

- Real-time face detection with webcam
- Lightweight and fast Haar Cascade model
- Simple and beginner-friendly code
- Modular structure for easy extension
---
## 🛠️ Technologies Used

| Tool / Library | Purpose |
|----------------|----------|
| Python 3 | Main programming language | 
| OpenCV | Image processing and face detection |
| Haar Cascade | Pretrained face detection model |
--- 
## 📦 Installation

1. Clone this repository: `bash git clone https://github.com/your-username/face-detection-opencv.git cd face-detection-opencv 
2. Install dependencies:
3. pip install opencv-python 
4. Download Haar Cascade file if not already included:
You can download it from OpenCV GitHub:
https://github.com/opencv/opencv/tree/master/data/haarcascades
---
## ▶️ Usage

Make sure your webcam is connected, then run:
python main.py 
Press q to exit the program.
---
## 🧠 How It Works

Loads the Haar Cascade face detection model
Reads frames from the webcam
Converts each frame to grayscale
Detects faces using detectMultiScale
Draws rectangles around detected faces
---
## 🌀 Example Output

Detected faces will appear like this:
[ Webcam stream with rectangles around faces ] 
---
## 📚 References

OpenCV Official Docs: https://docs.opencv.org/
Haar Cascade Tutorial: https://docs.opencv.org/master/db/d28/tutorial_cascade_classifier.html
