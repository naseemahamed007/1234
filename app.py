import streamlit as st
from transformers import pipeline

# Title
st.title("Emotional AI")

# User input
user_input = st.text_input("Type your message:")

# Button to analyze emotion
if st.button("Detect Emotion"):
    if user_input:
        # Load sentiment classifier
        classifier = pipeline("sentiment-analysis")
        result = classifier(user_input)
        label = result[0]['label']
        score = result[0]['score']

        # Emoji mapping
        emojis = {"POSITIVE":"😊","NEGATIVE":"😔","NEUTRAL":"😐"}
        emoji = emojis.get(label, "")

        # Display result
        st.success(f"{emoji} Detected Emotion: {label} ({score:.2f})")
    else:
        st.warning("Please enter a message to detect emotion.")
