"""
Server module for the Emotion Detection web application.
Provides endpoints for analyzing text and rendering the user interface.
"""
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask(__name__)

@app.route("/emotionDetector")
def emot_detector():
    """
    Endpoint to receive text string, analyze emotions via emotion_detector package,
    and return a formatted string response.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    
    # Task 7 - Activity 2: Manage empty/whitespace inputs safely
    if not text_to_analyze or not text_to_analyze.strip():
        return "Invalid text! Please try again!"

    response = emotion_detector(text_to_analyze)
    dominant_emotion = response['dominant_emotion']

    # Task 7 - Activity 2: Handle edge cases where dominant emotion maps to None
    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, 'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, 'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {dominant_emotion}."
    )

@app.route("/")
def render_index_page():
    """
    Renders the main index html template layout.
    """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    