import requests as req
import json

URL = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
Headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}


def emotion_detector(text_to_analyze):
    resp = req.post(URL, headers=Headers, json={"raw_document": {"text": text_to_analyze}})
    if resp.status_code == 400:
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }
    resp_dict = json.loads(resp.text)
    out = resp_dict["emotionPredictions"][0]["emotion"]
    t = max(out.items(), key=lambda x: x[1])
    out["dominant_emotion"] = t[0]
    return out   