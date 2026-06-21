"""
Flask server for Emotion Detection application.
"""

from flask import Flask, request
from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.route("/")
def home():
    """
    Home route to check if server is running.
    """
    return "Emotion Detector Running"


@app.route("/emotionDetector")
def detect():
    """
    Detect emotion from input text using emotion_detector function.
    """
    text = request.args.get("text")

    if not text:
        return "Invalid input"

    result = emotion_detector(text)
    return str(result)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False, use_reloader=False)
