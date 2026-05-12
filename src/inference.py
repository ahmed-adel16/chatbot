import json
import random
from transformers import pipeline

# -----------------------------
# Emotion model
# -----------------------------
emotion_model = pipeline(
    "text-classification",
    model="./emotion_model",
    tokenizer="./emotion_model",
    top_k=1
)

# -----------------------------
# Load response bank
# -----------------------------
with open("./data/response_bank.json", "r", encoding="utf-8") as f:
    responses = json.load(f)


def detect_language(text):
    arabic_range = range(0x0600, 0x06FF)

    for char in text:
        if ord(char) in arabic_range:
            return "ar"

    return "en"


def detect_intent(text):
    text_lower = text.lower()

    if any(word in text_lower for word in ["suicide", "kill myself", "end my life"]):
        return "crisis"

    if "help" in text_lower:
        return "help_request"

    if "why" in text_lower:
        return "question"

    return "normal"


def safety_response():
    return "I'm really sorry you're feeling this way. You might want to talk to someone you trust or a professional who can support you. You're not alone."


def safe_get_response(emotion, confidence, lang):

    # confidence logic
    if confidence >= 0.70:
        final_emotion = emotion
    elif confidence >= 0.50:
        final_emotion = emotion
    else:
        final_emotion = "neutral"
        print("low confidence")
    # fallback safety checks
    if final_emotion not in responses:
        final_emotion = "neutral"

    if lang not in responses[final_emotion]:
        lang = "en"

    return random.choice(responses[final_emotion][lang]), final_emotion


def predict_emotion(text):
    print(emotion_model.model.config.id2label)
    # 1. intent detection
    intent = detect_intent(text)

    if intent == "crisis":
        return "crisis", 1.0, safety_response()

    # 2. language detection
    lang = detect_language(text)

    # 3. emotion prediction
    result = emotion_model(text)

    emotion = result[0][0]["label"]
    print("first emotion is : ", emotion)
    confidence = float(result[0][0]["score"])
    print(confidence)
    # 4. response generation
    response, emotion = safe_get_response(emotion, confidence, lang)

    return emotion, confidence, response