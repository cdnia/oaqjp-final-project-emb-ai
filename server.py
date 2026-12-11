"""Flask server for the emotion detection web application."""

from flask import Flask, request
from EmotionDetection import emotion_detector


app = Flask("Emotion Detection Web App")


def run_emotion_detection():
    """Run the Flask application on localhost:5000."""
    app.run(host="0.0.0.0", port=5000)


@app.route("/emotionDetector")
def sent_detector():
    """Analyze text for emotions and return the formatted result."""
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


if __name__ == "__main__":
    run_emotion_detection()
