import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
import os

# === Step 1: Load validated FIRs ===
df_validated = pd.read_csv("validated_fir.csv")
valid_ids = df_validated["fir_id"].dropna().astype(int).tolist()

print("\n🔍 Validated FIRs available for judgment suggestion:")
print("Case IDs:", valid_ids)

fir_id = input("👉 Enter FIR ID to process: ")
try:
    fir_id = int(fir_id)
    if fir_id not in valid_ids:
        print("❌ FIR ID not found.")
        exit()
except:
    print("❌ Invalid input. Please enter a number.")
    exit()

# === Step 2: Load FIR metadata ===
df_fir = pd.read_csv("extracted_firs_labeled.csv")
fir_row = df_fir[df_fir["id"] == fir_id].iloc[0]
ipc_raw = fir_row.get("ipc_sections", "")
ipc_list = [s.strip() for s in str(ipc_raw).split(",") if s.strip()]
fir_pdf_link = f"fir_docs/fir_{fir_id}.pdf"

# === Step 3: Load training data and train model ===
df_train = pd.read_csv("fir_ml_training.csv")  # Columns: IPC_279, IPC_504, escalation_confirmed, outcome
X = df_train.drop(columns=["fir_id", "outcome"])
y = LabelEncoder().fit_transform(df_train["outcome"])
model = LogisticRegression()
model.fit(X, y)
label_encoder = LabelEncoder()
label_encoder.fit(df_train["outcome"])

# === Step 4: Build input vector ===
feature_names = X.columns.tolist()
input_features = dict.fromkeys(feature_names, 0)

# Mark IPCs present
for ipc in ipc_list:
    col_name = ipc.replace("IPC Section ", "IPC_")
    if col_name in input_features:
        input_features[col_name] = 1

# Ask user for clarification if needed
ipc_questions = {
    "IPC_504": "Did the words provoke escalation?",
    "IPC_506": "Were specific threats made?",
    "IPC_279": "Was there property damage or injury?",
    "IPC_427": "Was property intentionally damaged?"
}

print("\n🧑‍⚖️ Clarify FIR details:")
for ipc_col, question in ipc_questions.items():
    if input_features.get(ipc_col) == 1 and "escalation_confirmed" in input_features:
        ans = input(f"{question} [yes/no]: ").strip().lower()
        input_features["escalation_confirmed"] = 1 if ans == "yes" else 0

# === Step 5: Predict outcome ===
input_df = pd.DataFrame([input_features])
pred = model.predict(input_df)
predicted_outcome = label_encoder.inverse_transform(pred)[0]

# === Step 6: Save suggestion ===
suggestion = {
    "fir_id": fir_id,
    "suggested_outcome": predicted_outcome,
    "precedent_id": "LogisticML",
    "reasoning_summary": f"Prediction based on IPC flags and user clarification.",
    "ipc_sections": ", ".join(ipc_list),
    "fir_pdf_link": fir_pdf_link
}

out_file = "suggested_judgments.csv"
exists = os.path.exists(out_file)
pd.DataFrame([suggestion]).to_csv(out_file, mode="a" if exists else "w",
                                   index=False, encoding="utf-8-sig",
                                   header=not exists)

# === Step 7: Show result ===
print("\n📄 Judgment Suggestion:")
for key, value in suggestion.items():
    print(f"{key}: {value}")
print(f"\n✅ Saved to '{out_file}'")
