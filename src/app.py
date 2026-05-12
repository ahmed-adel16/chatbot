import streamlit as st
from inference import predict_emotion

# ---------------------------
# Page config
# ---------------------------

st.set_page_config(page_title="Emotion Chatbot", layout="centered", page_icon="🧠")

st.title("🧠 Emotion Chatbot")

# ---------------------------
# Session state (WITH WELCOME MESSAGE)
# ---------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Welcome! I'm here to listen and understand how you're feeling. Feel free to talk to me anytime.",
            "emotion": "neutral",
            "confidence": 1.0,
            "suggestion": "💡 Start by telling me how your day is going.",
            "color": "#95A5A6"
        }
    ]

# ---------------------------
# Suggestions
# ---------------------------

def get_suggestion(emotion):
    if emotion == "sad":
        return "💡 Try talking to someone you trust or take a short break."
    elif emotion == "angry":
        return "💡 Take deep breaths and step away for a moment."
    elif emotion == "fear":
        return "💡 Write down what is worrying you to understand it better."
    elif emotion == "joy":
        return "💡 Enjoy the moment and share your happiness."
    elif emotion == "love":
        return "💡 Cherish this feeling ❤️"
    elif emotion == "surprise":
        return "💡 Take a moment to process what happened."
    else:
        return "💡 Stay balanced and take care of yourself."

# ---------------------------
# Emotion colors
# ---------------------------

def emotion_color(emotion):
    colors = {
        "sad": "#4A90E2",
        "angry": "#E74C3C",
        "fear": "#9B59B6",
        "joy": "#2ECC71",
        "love": "#E91E63",
        "surprise": "#F39C12",
        "neutral": "#95A5A6"
    }
    return colors.get(emotion, "#FFFFFF")

# ---------------------------
# Chat history render
# ---------------------------

for msg in st.session_state.messages:
    if msg["role"] == "user":
        with st.chat_message("user"):
            st.write(msg["content"])

    else:
        with st.chat_message("assistant"):

            html = f"""
            <div style="
                padding:14px;
                border-radius:12px;
                background-color:#2b2b2b;
                border-left:6px solid {msg['color']};
                color:white;
                font-family:Arial;
            ">

                <!-- MAIN RESPONSE -->
                <div style="
                    font-size:18px;
                    font-weight:600;
                    margin-bottom:12px;
                ">
                    {msg['content']}
                </div>

                <!-- META -->
                <div style="
                    display:flex;
                    gap:10px;
                    font-size:12px;
                ">

                    <div style="
                        background:#444;
                        padding:4px 8px;
                        border-radius:8px;
                    ">
                        🎭 {msg['emotion']}
                    </div>

                    <div style="
                        background:#333;
                        padding:4px 8px;
                        border-radius:8px;
                    ">
                        📊 Confidence: {msg['confidence']:.2f}
                    </div>

                </div>

                <!-- SUGGESTION -->
                <div style="
                    margin-top:10px;
                    font-size:13px;
                    color:#bbb;
                    border-top:1px solid #444;
                    padding-top:8px;
                ">
                    💡 {msg['suggestion']}
                </div>

            </div>
            """

            st.components.v1.html(html, height=220)

# ---------------------------
# Input box
# ---------------------------

user_input = st.chat_input("Type your message...")

if user_input:

    # user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # prediction
    emotion, confidence, response = predict_emotion(user_input)

    suggestion = get_suggestion(emotion)
    color = emotion_color(emotion)

    # assistant message
    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "emotion": emotion,
        "confidence": confidence,
        "suggestion": suggestion,
        "color": color
    })

    st.rerun()