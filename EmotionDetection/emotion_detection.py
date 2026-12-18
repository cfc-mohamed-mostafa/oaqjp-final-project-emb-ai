"""Call the IBM Skills Network Watson NLP EmotionPredict endpoint."""

import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}


EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return the five Watson scores and the highest-scoring emotion."""
    if not text_to_analyze or not text_to_analyze.strip():
        return _invalid_result()

    response = requests.post(
        URL,
        json={"raw_document": {"text": text_to_analyze}},
        headers=HEADERS,
        timeout=(5, 15),
    )
    if response.status_code == 400:
        return _invalid_result()
    response.raise_for_status()
    prediction = response.json()["emotionPredictions"][0]["emotion"]
    scores = {emotion: prediction[emotion] for emotion in EMOTIONS}
    return {**scores, "dominant_emotion": max(scores, key=scores.get)}


def _invalid_result():
    """Return the required shape for text that cannot be analyzed."""
    return dict.fromkeys((*EMOTIONS, "dominant_emotion"))
