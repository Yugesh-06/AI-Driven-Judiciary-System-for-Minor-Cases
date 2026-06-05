import pandas as pd
import os
import re

# === Step 1: Load FIR IDs ===
try:
    df_extracted = pd.read_csv("extracted_firs_labeled.csv")
    fir_ids = df_extracted["id"].tolist()
except:
    print("❌ Couldn't load 'extracted_firs_labeled.csv'")
    exit()

print("🔎 FIRs available for validation:", fir_ids)
selected_id = input("Enter FIR ID to validate: ")

try:
    selected_id = int(selected_id)
    if selected_id not in fir_ids:
        print("❌ Invalid ID")
        exit()
except:
    print("❌ Please enter a number.")
    exit()

# === Step 2: Load FIR text ===
filename = f"fir_docs/fir_{selected_id}.txt"
if not os.path.exists(filename):
    print("❌ File not found:", filename)
    exit()

with open(filename, "r", encoding="utf-8") as f:
    text = f.read()

# === Step 3: Validator ===
def validate_fir(text):
    issues = []

    checks = {
        "date": bool(re.search(r"\b(?:\w+\s+\d{1,2}(?:st|nd|rd|th)?(?:,)?\s+\d{4})", text)),
        "location": bool(re.search(r"\b(Police Station|near|in|at)\b\s+\w+", text)),
        "ipc": bool(re.search(r"IPC\s+Section\s+\d+", text, flags=re.IGNORECASE)),
        "accused": bool(re.search(r"against\s+\w+", text, flags=re.IGNORECASE)),
        "complainant": bool(re.search(r"(filed|lodged)\s+(a\s+)?complaint", text, flags=re.IGNORECASE))
    }

    for field, present in checks.items():
        if not present:
            issues.append(field)

    contradictions = []
    if "no witness" in text.lower() and "statement" in text.lower():
        contradictions.append("Contradiction: says 'no witness' but mentions 'statement'")

    return issues, contradictions

missing_fields, contradictions = validate_fir(text)

# === Step 4: Ask user to fix missing fields ===
filled = {}
if missing_fields:
    print("\n📌 Missing fields detected. Please provide the following:")
    for field in missing_fields:
        user_input = input(f"Enter value for '{field}': ")
        filled[field] = user_input.strip()

# === Step 5: Update extracted_firs_labeled.csv ===
index = df_extracted[df_extracted["id"] == selected_id].index[0]

for field, value in filled.items():
    if field == "date":
        df_extracted.at[index, "dates"] = value
    elif field == "location":
        df_extracted.at[index, "locations"] = value
    elif field == "ipc":
        df_extracted.at[index, "ipc_sections"] = value
    elif field == "accused" or field == "complainant":
        # If persons is empty, create new list
        if df_extracted.at[index, "persons"] in ("", "None"):
            df_extracted.at[index, "persons"] = value
        else:
            df_extracted.at[index, "persons"] += ", " + value

df_extracted.to_csv("extracted_firs_labeled.csv", index=False, encoding="utf-8-sig")
print("✅ extracted_firs_labeled.csv updated")

# === Step 6: Show Validation Result ===
final_status = "✅ Pass" if not contradictions else "❌ Issues Found"
print("\n🧾 Final Validation Report:")
print(f"FIR ID: {selected_id}")
print(f"Validation Status: {final_status}")
print(f"Missing Fields Filled: {', '.join(missing_fields) or 'None'}")
print(f"Contradictions: {', '.join(contradictions) or 'None'}")

# === Step 7: Save to validated_fir.csv ===
result = {
    "fir_id": selected_id,
    "validation_status": final_status,
    "missing_fields": ", ".join(missing_fields) or "None",
    "contradictions": ", ".join(contradictions) or "None"
}

file = "validated_fir.csv"
exists = os.path.exists(file)
df_out = pd.DataFrame([result])
df_out.to_csv(file, mode='a' if exists else 'w', index=False, encoding="utf-8-sig", header=not exists)

print(f"💾 Saved to {file}")
