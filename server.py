"""Flask server for the Emotion Detection web application."""

from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask("Simple Emotion Detection Web App")


def run_emotion_detection():
    """Main function to run the Emotion Detection application."""
    app.run(host="0.0.0.0", port=5000)


@app.route("/emotionDetector")
def sent_detector():
    """Handle the emotion detection request and return the result."""
    text_to_detect = request.args.get("textToAnalyze")
    response = emotion_detector(text_to_detect)
    if response["dominant_emotion"] is None:
        return "Invalid text! Please try again!"
    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is {response['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    """Render the main application page over the Flask channel."""
    return render_template("index.html")


if __name__ == "__main__":
    run_emotion_detection()
