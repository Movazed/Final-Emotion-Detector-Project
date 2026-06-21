import unittest
from EmotionDetection import emotion_detector

class TestEmotion(unittest.TestCase):

    def test_positive(self):
        result = emotion_detector("I am happy")
        self.assertIn("dominant_emotion", result)

    def test_empty(self):
        result = emotion_detector("")
        self.assertIn("error", result)

if __name__ == "__main__":
    unittest.main()
