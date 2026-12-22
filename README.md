# IMDb Movie Review Sentiment Analysis
[![Open in Streamlit] https://sentimentanalysisimdb1-jfahgnvqbmjsndywwtvbue.streamlit.app/)

**Live App:** https://sentimentanalysisimdb1-jfahgnvqbmjsndywwtvbue.streamlit.app/
A machine learning project that classifies IMDb movie reviews as **Positive** or **Negative** using a trained Keras deep learning model, complete with an interactive web app for live predictions.

## 📂 Project Structure

```text
Sentiment_Analysis_Imdb1./
├── Sentimental Analysis.ipynb   # Data preprocessing, model training, and evaluation
├── app.py                       # Web application for serving live sentiment predictions
└── sentiment_model.keras        # Saved Keras model used by app.py
```

*(Note: `.idea/` contains local IDE configuration files and is not required to run the project.)*

## ✨ Features

- **End-to-End Pipeline:** Covers text preprocessing, tokenization/padding, model training, and evaluation in `Sentimental Analysis.ipynb`.
- **Saved Model:** Exports the trained network as `sentiment_model.keras` for quick inference without retraining.
- **Interactive App:** Run `app.py` to enter custom movie reviews and get real-time sentiment predictions.

## 🛠️ Tech Stack

- **Language:** Python
- **Deep Learning:** TensorFlow / Keras
- **Data Processing:** preprocessed 
- **Web Framework:** [ Streamlit]
- **Dataset:** IMDb Movie Reviews Dataset

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/aaqibmohammad280-gif/Sentiment_Analysis_Imdb1..git](https://github.com/aaqibmohammad280-gif/Sentiment_Analysis_Imdb1..git)
cd Sentiment_Analysis_Imdb1.
```

### 2. Install dependencies
```bash
pip install tensorflow numpy pandas [streamlit/flask/gradio]
```
*(Consider adding a `requirements.txt` file later so others can install exact versions with `pip install -r requirements.txt`.)*

### 3. Run the application
If using **Streamlit**:
```bash
streamlit run app.py
```
If using **Flask / Python script**:
```bash
python app.py
```

## 📊 Model Overview

- **Architecture:** [e.g., Embedding → LSTM / SimpleRNN / Dense]
- **Loss Function:** Binary Cross-Entropy
- **Accuracy:** [90% on test set]

## 💡 Usage

1. Launch the app using the command above.
2. Type or paste a movie review into the input box.
3. Submit to view the predicted sentiment (**Positive** / **Negative**) and confidence score.

## 👤 Author

**Mohammad Aaqib** ([@aaqibmohammad280-gif](https://github.com/aaqibmohammad280-gif))
