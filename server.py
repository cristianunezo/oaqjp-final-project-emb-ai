"""Flask application for emotion detection on user input text."""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

APP = Flask("Emotion Detector")


@APP.route("/emotionDetector")
def sent_detector():
    """Analyze text from query string and return emotion scores or an error message."""
    text_to_analyze = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_analyze)

    anger = response["anger"]
    disgust = response["disgust"]
    fear = response["fear"]
    joy = response["joy"]
    sadness = response["sadness"]
    dominant_emotion = response["dominant_emotion"]

    if dominant_emotion is None:
        return "Invalid text! Please try again!"

    return (
        f"For the given statement, the system response is 'anger': {anger}, "
        f"'disgust': {disgust}, 'fear': {fear}, 'joy': {joy} and "
        f"'sadness': {sadness}. The dominant emotion is {dominant_emotion}."
    )


@APP.route("/")
def render_index_page():
    """Render the main index page of the web application."""
    return render_template("index.html")


if __name__ == "__main__":
    APP.run(host="0.0.0.0", port=5000)
