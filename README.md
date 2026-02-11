# 💭 Sentiment Analysis App

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web_App-000000?logo=flask&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikit-learn&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-UI-06B6D4?logo=tailwindcss&logoColor=white)
![NLTK](https://img.shields.io/badge/NLTK-Corpus-4B8BBE)
![License](https://img.shields.io/badge/License-MIT-green)

> **Web-based sentiment analysis app that classifies text as Positive or Negative with confidence scores — built with Flask, scikit-learn TF-IDF + Logistic Regression, and a Tailwind CSS frontend.**

**Author:** Jayanth — BITS Pilani Dubai Campus

---

## 🎯 Features

| Feature | Description |
|:--------|:-----------|
| 🧠 **ML Classification** | TF-IDF + Logistic Regression trained on NLTK movie_reviews |
| 📊 **Confidence Score** | Shows prediction probability for each classification |
| 🌐 **Web Interface** | Clean Tailwind CSS UI with loading animations |
| 🔌 **REST API** | `/analyze` POST endpoint for programmatic access |
| 🚀 **Deploy-Ready** | Configured for Render.com with Gunicorn |

---

## 🏗️ Architecture

```
┌──────────────────────────────────────┐
│           Flask Application          │
│                                      │
│  ┌──────────┐    ┌───────────────┐   │
│  │  Web UI   │    │  /analyze    │   │
│  │  (HTML +  │    │  POST API    │   │
│  │  Tailwind)│    │              │   │
│  └─────┬────┘    └──────┬───────┘   │
│        └────────┬───────┘            │
│                 ▼                    │
│     ┌──────────────────────┐         │
│     │  sentiment_model.pkl │         │
│     │  (TF-IDF + LogReg)  │         │
│     └──────────────────────┘         │
│                                      │
│  Training Pipeline:                  │
│  NLTK movie_reviews → TF-IDF        │
│  (1-2 grams) → LogisticRegression   │
│  → joblib.dump()                    │
└──────────────────────────────────────┘
```

---

## ⚙️ Tech Stack

| Component | Technology |
|:----------|:-----------|
| **Backend** | Flask |
| **ML** | scikit-learn (TfidfVectorizer + LogisticRegression) |
| **Training Data** | NLTK movie_reviews corpus |
| **Frontend** | HTML + Tailwind CSS |
| **Production Server** | Gunicorn |
| **Deployment** | Render.com |

---

## 🚀 Quick Start

```bash
# Clone
git clone https://github.com/jayzz999/Sentiment-Analysis-App.git
cd Sentiment-Analysis-App

# Install
pip install -r requirements.txt

# Train model (creates sentiment_model.pkl)
python train_model.py

# Run app
python app.py
```

Opens at `http://localhost:5000`

---

## 📁 Project Structure

```
sentiment-analysis-app/
├── app.py                 # Flask web server + UI
├── train_model.py         # Model training script
├── sentiment_model.pkl    # Pre-trained model (~19 MB)
├── requirements.txt       # Dependencies
└── README.md              # This file
```

---

## 🔌 API Usage

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "This movie was absolutely fantastic!"}'
```

Response:
```json
{
  "sentiment": "Positive",
  "confidence": 0.92
}
```

---

## 🚢 Deploy to Render

1. Push to GitHub
2. Create a new **Web Service** on [Render](https://render.com)
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `gunicorn app:app`

---

> **Simple, fast sentiment classification — from training to deployment.**
