import pandas as pd
import re
import joblib
from transformers import pipeline
from dateutil import parser as dateparser
import spacy

# === Load Models & Data ===
df = pd.read_csv("firs.csv")
model = joblib.load("fir_classifier.pkl")
vectorizer = joblib.load("fir_vectorizer.pkl")
ner = pipeline("ner", model="dslim/bert-base-NER", aggregation_strategy="simple")

# === Helpers ===

# 👤 Clean camel-cased words: "NehaSharma" → "Neha Sharma"
def fix_camel_case(text):
    return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", text)

# 📅 Extract natural date strings using regex + validation
def extract_dates(text):
    patterns = re.findall(r"\b(?:\w+\s+\d{1,2}(?:st|nd|rd|th)?(?:,)?\s+\d{4})", text)
    dates = []
    for match in patterns:
        try:
            dateparser.parse(match)
            dates.append(match)
        except:
            pass
    return list(set(dates))

# 🧠 Entity Extractor with cleaned names


# Load spaCy
nlp = spacy.load("en_core_web_sm")

def extract_entities(text):
    cleaned_text = fix_camel_case(text)
    
    # 🔍 spaCy for PERSON names
    doc = nlp(cleaned_text)
    persons = [ent.text for ent in doc.ents if ent.label_ == "PERSON"]

    # 🤖 BERT for locations
    ner_result = ner(cleaned_text)
    locations = []
    for ent in ner_result:
        if ent["entity_group"] == "LOC":
            word = ent["word"].replace("##", "").strip()
            if word not in locations:
                locations.append(word)

    # 🧠 Extract dates via regex
    dates = extract_dates(cleaned_text)

    # ⚖️ IPC Sections via regex
    ipc_sections = re.findall(r"IPC\s+Section\s+\d+", cleaned_text, flags=re.IGNORECASE)

    return {
        "persons": list(set(persons)),
        "dates": list(set(dates)),
        "locations": locations,
        "ipc_sections": ipc_sections
    }

# === Process FIRs ===
extracted_data = []

for _, row in df.iterrows():
    text = row["text"]
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]
    label = "Minor" if prediction == 1 else "Major"

    if label != "Minor":
        continue

    entities = extract_entities(text)
    extracted_data.append({
        "id": row["id"],
        "persons": ", ".join(entities["persons"]) or "None",
        "dates": ", ".join(entities["dates"]) or "None",
        "locations": ", ".join(entities["locations"]) or "None",
        "ipc_sections": ", ".join(entities["ipc_sections"]) or "None",
        "original_text": text,
        "prediction": prediction,
        "label": label
    })

# === Save Output ===
extracted_df = pd.DataFrame(extracted_data)
extracted_df.to_csv("extracted_firs_labeled.csv", index=False, encoding="utf-8-sig")
print("✅ Extracted Minor FIRs saved to 'extracted_firs_labeled.csv'")
