def emotion_detector(text):
    if not text:
        return {"error": "Invalid text"}

    # Dummy output (replace with Watson if needed)
    emotions = {
        "anger": 0.1,
        "joy": 0.7,
        "sadness": 0.1,
        "fear": 0.05,
        "disgust": 0.05
    }

    dominant = max(emotions, key=emotions.get)

    return {
        "emotions": emotions,
        "dominant_emotion": dominant
    }