import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# === Step 1: Load FIR training dataset ===
df = pd.read_csv("fir_ml_training.csv")

# === Step 2: Prepare feature matrix and labels ===
X = df.drop(columns=["fir_id", "outcome"])
y_raw = df["outcome"]
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(y_raw)

# === Step 3: Train-test split ===
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# === Step 4: Train the classifier ===
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# === Step 5: Predict on test set ===
y_pred = model.predict(X_test)

# === Step 6: Evaluate model ===
accuracy = accuracy_score(y_test, y_pred)
print(f"\n🔍 Model Accuracy: {accuracy:.2%}")

# === Step 7: Classification metrics ===
target_names = label_encoder.inverse_transform(sorted(set(y)))
print("\n📄 Classification Report:")
print(classification_report(y_test, y_pred, target_names=target_names))

# === Step 8: Confusion Matrix visualization ===
ConfusionMatrixDisplay.from_estimator(
    model, X_test, y_test, display_labels=target_names, cmap="Blues"
)
plt.title("⚖️ Judgment Prediction: Confusion Matrix")
plt.tight_layout()
plt.show()
