import rclpy
from rclpy.executors import MultiThreadedExecutor
from emotion_companion_bot.emotion_detector import EmotionDetector
from emotion_companion_bot.speech_responder import SpeechResponder

def main(args=None):
    rclpy.init(args=args)
    detector = EmotionDetector()
    responder = SpeechResponder()

    executor = MultiThreadedExecutor()
    executor.add_node(detector)
    executor.add_node(responder)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        detector.destroy_node()
        responder.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()