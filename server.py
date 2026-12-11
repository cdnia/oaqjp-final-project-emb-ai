from flask import Flask, request
from EmotionDetection import emotion_detector 

app = Flask("Simple Emotion Detection Web App")


def run_emotion_detection():
    """Main function to run the Emotion Detection application."""
    app.run(host="0.0.0.0", port=5000)


@app.route("/emotionDetector")
def sent_detector():
    text_to_detect = request.args.get("textToAnalyze")
    if not text_to_detect:
        return "Invalid text! Please try again!"
    response = emotion_detector(text_to_detect)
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