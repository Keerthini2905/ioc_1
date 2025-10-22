import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import pyttsx3

responses = {
    "happy": "You look great today, keep smiling!",
    "sad": "Hey, don’t worry. Everything will be okay.",
    "neutral": "Hope you're having a peaceful day."
}

class SpeechResponder(Node):
    def __init__(self):
        super().__init__('speech_responder')
        self.subscription = self.create_subscription(String, 'emotion_topic', self.respond, 10)
        self.engine = pyttsx3.init()

    def respond(self, msg):
        emotion = msg.data
        response = responses.get(emotion, "I'm here for you.")
        self.get_logger().info(f'Responding: {response}')
        self.engine.say(response)
        self.engine.runAndWait()