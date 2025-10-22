import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

# Load a pre-trained emotion detection model (Haar cascades + simple rules)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

class EmotionDetector(Node):
    def __init__(self):
        super().__init__('emotion_detector')
        self.publisher_ = self.create_publisher(String, 'emotion_topic', 10)
        self.timer = self.create_timer(3.0, self.detect_emotion)
        self.cap = cv2.VideoCapture(0)

    def detect_emotion(self):
        ret, frame = self.cap.read()
        if not ret:
            self.get_logger().info('Camera not accessible.')
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        emotion = "neutral"
        for (x, y, w, h) in faces:
            face = gray[y:y+h, x:x+w]
            brightness = np.mean(face)
            # Simple emotion inference based on brightness
            if brightness > 150:
                emotion = "happy"
            elif brightness < 90:
                emotion = "sad"
            else:
                emotion = "neutral"

        self.publisher_.publish(String(data=emotion))
        self.get_logger().info(f'Published Emotion: {emotion}')