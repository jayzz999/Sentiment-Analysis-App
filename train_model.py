import nltk
from nltk.corpus import movie_reviews
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib
import os

print("Starting model training...")

# --- 1. Download NLTK data ---
# We need the 'movie_reviews' corpus
print("Downloading NLTK 'movie_reviews' corpus...")
try:
    nltk.data.find('corpora/movie_reviews')
except LookupError:
    nltk.download('movie_reviews')
print("Download complete.")

# --- 2. Load and Prepare Data ---
print("Loading and preparing data...")
# Load documents: list of (word_list, category) tuples
documents = [(list(movie_reviews.words(fileid)), category)
             for category in movie_reviews.categories()
             for fileid in movie_reviews.fileids(category)]

# Shuffle the documents
random.shuffle(documents)

# Convert documents to a format scikit-learn understands
# X (reviews) = list of "joined word strings"
# y (labels) = list of "pos" or "neg"
X_train = [" ".join(doc) for doc, category in documents]
y_train = [category for doc, category in documents]
print(f"Loaded {len(X_train)} reviews for training.")

# --- 3. Define and Train the Model ---
# We'll use a Pipeline to bundle the feature extractor and the classifier.
# This makes it easy to use in production.

# TfidfVectorizer: Converts text into numerical features (TF-IDF vectors)
# LogisticRegression: A simple, effective classifier for text.
pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english', ngram_range=(1, 2))),
    ('clf', LogisticRegression(solver='liblinear', C=10, random_state=42)),
])

print("Training the model... (This may take a minute or two)")
# Train the pipeline on our data
pipeline.fit(X_train, y_train)

print("Model training complete.")

# --- 4. (Optional) Evaluate the Model ---
# Let's see how well it did on the training data
y_pred = pipeline.predict(X_train)
print("\n--- Model Evaluation on Training Data ---")
print(classification_report(y_train, y_pred))
print("-------------------------------------------\n")


# --- 5. Save the Model ---
MODEL_FILENAME = 'sentiment_model.pkl'
print(f"Saving trained model pipeline to {MODEL_FILENAME}...")
# Use joblib to save the entire pipeline
joblib.dump(pipeline, MODEL_FILENAME)

print(f"\nSUCCESS! Model is trained and saved as '{MODEL_FILENAME}'.")
print("You can now run 'app.py' to start the web server.")