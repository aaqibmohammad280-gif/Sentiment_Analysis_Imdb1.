import re
import numpy as np
import streamlit as st
import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing.sequence import pad_sequences

st.set_page_config(page_title="Sentiment Analysis (IMDb)", layout="wide")
st.title("Sentiment Analysis (IMDb)")


@st.cache_resource
def load_resources():
    model = tf.keras.models.load_model("sentiment_model.keras")
    word_index = imdb.get_word_index()
    return model, word_index


model, word_index = load_resources()


def predict_sentiment(review_text: str):
    text = re.sub(r"[^a-zA-Z\s]", "", review_text.lower())
    words = text.split()

    encoded = [1]  # Start token
    for word in words:
        idx = word_index.get(word, -1) + 3
        if 3 <= idx < 10000:
            encoded.append(idx)
        else:
            encoded.append(2)  # Unknown word

    padded = pad_sequences([encoded], maxlen=500, padding="pre")
    score = float(model.predict(padded, verbose=0)[0][0])
    sentiment = "Positive" if score >= 0.5 else "Negative"
    return sentiment, score


selected_text = st.text_input("Enter your text")

if st.button("Analyze"):
    if not selected_text.strip():
        st.warning("Please enter a review first.")
    else:
        sentiment, score = predict_sentiment(selected_text)
        st.subheader(f"Sentiment: {sentiment}")
