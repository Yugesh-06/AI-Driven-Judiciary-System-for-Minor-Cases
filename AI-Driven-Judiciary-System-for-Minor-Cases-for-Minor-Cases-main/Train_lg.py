import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

# Load labeled FIR training data
df = pd.read_csv("fir.csv")

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words="english")
X = vectorizer.fit_transform(df["text"])
y = df["label"]

# Train logistic regression model
model = LogisticRegression()
model.fit(X, y)

# Save model and vectorizer
joblib.dump(model, "fir_classifier.pkl")
joblib.dump(vectorizer, "fir_vectorizer.pkl")

print("✅ Model trained and saved: fir_classifier.pkl, fir_vectorizer.pkl")
