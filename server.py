"""Flask server for the Emotion Detector application."""

from flask import Flask, request, render_template
from EmotionDetection.emotion_detection import emotion_detector

app = Flask(__name__)


@app.route("/emotionDetector")
def emotion_detector_route():
    """Analyze the text passed in the query string and return a formatted response."""
    # Get the text from the query string; treat a missing parameter as blank
    text_to_analyze = request.args.get('textToAnalyze', '')

    # Run the emotion analysis
    result = emotion_detector(text_to_analyze)

    # Handle blank or invalid input
    if result['dominant_emotion'] is None:
        return "Invalid text! Please try again!"

    # Format the response as requested
    return (
        f"For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


@app.route("/")
def render_index_page():
    ''' This function initiates the rendering of the main application
        page over the Flask channel
    '''
    return render_template('index.html')


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
	