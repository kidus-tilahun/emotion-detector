"""
Unit tests for the Emotion Detection application.
"""
import unittest
from EmotionDetection import emotion_detector

class TestEmotionDetector(unittest.TestCase):
    """Test suite for validating emotion detection accuracy."""

    def test_joy(self):
        """Test for dominant emotion: Joy"""
        result = emotion_detector("I am glad this happened")
        self.assertEqual(result['dominant_emotion'], 'joy')

    def test_anger(self):
        """Test for dominant emotion: Anger"""
        result = emotion_detector("I am really mad about this")
        self.assertEqual(result['dominant_emotion'], 'anger')

    def test_disgust(self):
        """Test for dominant emotion: Disgust"""
        result = emotion_detector("I am disaffected with how it turned out")
        self.assertEqual(result['dominant_emotion'], 'disgust')

    def test_fear(self):
        """Test for dominant emotion: Fear"""
        result = emotion_detector("I am really scared that this will happen")
        self.assertEqual(result['dominant_emotion'], 'fear')

    def test_sadness(self):
        """Test for dominant emotion: Sadness"""
        result = emotion_detector("I am so sad about this")
        self.assertEqual(result['dominant_emotion'], 'sadness')

if __name__ == '__main__':
    unittest.main()