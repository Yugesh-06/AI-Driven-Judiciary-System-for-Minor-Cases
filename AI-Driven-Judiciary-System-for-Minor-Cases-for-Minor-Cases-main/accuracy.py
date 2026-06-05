import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

# Step 1: Load your dataset
df = pd.read_csv("fir_ml_training.csv")

# Step 2: Prepare features and labels
X = df.drop(columns=["fir_id", "outcome"])
y = LabelEncoder().fit_transform(df["outcome"])

# Step 3: Split into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 4: Train the model
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 5: Predict and calculate accuracy
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"🔍 Model Accuracy: {acc:.2%}")
