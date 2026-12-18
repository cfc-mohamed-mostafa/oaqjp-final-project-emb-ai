# Final project

This IBM Skills Network course project uses Watson NLP EmotionPredict to score anger, disgust, fear, joy, and sadness in text. The Flask app also reports the emotion with the highest score.

## Run

```bash
python3 -m pip install -r requirements.txt
python3 server.py
```

Open http://localhost:5000. Enter a sentence and select **Run Sentiment Analysis**.

The course Watson endpoint must be reachable from your environment. Use the IBM Skills Network lab if the service is not reachable locally. Blank input displays `Invalid text! Please try again!`. A service outage is reported separately.

## Test and lint

```bash
python3 test_emotion_detection.py  # Requires access to the course Watson service
python3 -m pip install pylint
python3 -m pylint server.py
```
