from transformers import pipeline

emotion_pipeline = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=1
)

def detect_emotion(text: str):
    result = emotion_pipeline(text)

    emotion = result[0][0]["label"]
    score = round(result[0][0]["score"], 3)

    return {
        "emotion": emotion,
        "confidence": score
    }