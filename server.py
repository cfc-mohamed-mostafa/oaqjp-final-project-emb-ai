"""Deploy the emotion detector as a Flask application."""

from flask import Flask, Response, render_template, request
from requests.exceptions import RequestException

from EmotionDetection import emotion_detector

app = Flask(__name__)


@app.get("/")
def render_index_page():
    """Display the input form."""
    return render_template("index.html")


@app.get("/emotionDetector")
def detect_emotion():
    """Analyze the submitted text and display the model's scores."""
    text = request.args.get("textToAnalyze", "")
    try:
        scores = emotion_detector(text)
    except (RequestException, ValueError, KeyError, IndexError, TypeError):
        app.logger.exception("Watson emotion analysis failed")
        return Response(
            "Emotion analysis is unavailable. Please try again later.",
            status=503,
            mimetype="text/plain",
        )

    if scores["dominant_emotion"] is None:
        return Response("Invalid text! Please try again!", status=400, mimetype="text/plain")

    return Response(format_scores(scores), mimetype="text/plain")


def format_scores(scores):
    """Format the five scores and dominant emotion for the browser."""
    return (
        f"For the given statement, the system response is 'anger': {scores['anger']}, "
        f"'disgust': {scores['disgust']}, 'fear': {scores['fear']}, "
        f"'joy': {scores['joy']} and 'sadness': {scores['sadness']}. "
        f"The dominant emotion is {scores['dominant_emotion']}."
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
