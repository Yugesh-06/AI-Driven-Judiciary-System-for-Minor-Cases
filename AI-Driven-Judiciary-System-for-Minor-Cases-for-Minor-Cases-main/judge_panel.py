import pandas as pd
import os
from docx import Document

# === Step 1: Load suggested judgment ===
df_suggestions = pd.read_csv("suggested_judgments.csv")
fir_id = int(input("👉 Enter FIR ID for judge panel: "))

if fir_id not in df_suggestions["fir_id"].values:
    print("❌ FIR ID not found in suggested judgments.")
    exit()

row = df_suggestions[df_suggestions["fir_id"] == fir_id].iloc[-1]

print("\n📄 FIR Document:")
print("File:", row["fir_pdf_link"])

print("\n🔍 Suggested Judgment Details:")
print(f"Suggested Outcome: {row['suggested_outcome']}")
print(f"Based on Precedent ID: {row['precedent_id']}")

# === Step 2: Get precedent summary from judgments.csv ===
precedent_id = row["precedent_id"]
summary_text = ""
if precedent_id.startswith("J"):
    if os.path.exists("judgments.csv"):
        df_judgments = pd.read_csv("judgments.csv")
        match = df_judgments[df_judgments["precedent_id"] == precedent_id]
        if not match.empty:
            summary_text = match.iloc[0]["summary"]
            print("🧠 Precedent Summary:\n", summary_text)
        else:
            print("⚠️ Precedent ID not found in judgments.csv")
    else:
        print("⚠️ judgments.csv not found.")
else:
    print("ℹ️ No precedent summary available for this fallback.")

# === Step 3: Begin case verification ===
start = input("\n👨‍⚖️ Shall we start the case verification? [yes/no]: ").strip().lower()
if start != "yes":
    print("🛑 Case verification aborted.")
    exit()

# === Step 4: Record hearing ===
questions_asked = input("\n✍️ What were the key questions asked during the hearing?\n")
decision = input("\n🧾 Was judgment provided? [yes/no]: ").strip().lower()

# === Step 5: Create hearing document ===
doc = Document()
doc.add_heading("Case Hearing Summary", level=1)

doc.add_paragraph(f"FIR ID: {fir_id}")
doc.add_paragraph(f"FIR File: {row['fir_pdf_link']}")
doc.add_paragraph("Suggested Judgment Outcome: " + row["suggested_outcome"])
doc.add_paragraph("Reasoning Summary:\n" + row["reasoning_summary"])
doc.add_paragraph("\nQuestions Asked During Hearing:\n" + questions_asked)

if decision == "yes":
    # === Record final judgment ===
    final_summary = input("\n📘 Enter full judgment (summary):\n")
    outcome = input("📌 Enter final outcome (e.g. Warning issued, ₹500 fine): ").strip()

    # === Update judgments.csv ===
    df_judgments = pd.read_csv("judgments.csv") if os.path.exists("judgments.csv") else pd.DataFrame(columns=[
        "precedent_id", "ipc_sections", "outcome", "summary"
    ])
    new_id = f"J{len(df_judgments) + 1:03d}"
    df_judgments.loc[len(df_judgments)] = {
        "precedent_id": new_id,
        "ipc_sections": row["ipc_sections"],
        "outcome": outcome,
        "summary": final_summary
    }
    df_judgments.to_csv("judgments.csv", index=False)
    print(f"\n✅ Judgment recorded with precedent ID: {new_id}")

    # === Save judgment document ===
    doc.add_paragraph("\nFinal Judgment Summary:\n" + final_summary)
    doc.add_paragraph("Judgment Outcome: " + outcome)
    filename = f"judgement_declared/fir_{fir_id}_judged.docx"
    doc.save(filename)
    print(f"📄 Saved to: {filename}")
else:
    # === Save next hearing document ===
    doc.add_paragraph("\n⏳ Judgment not delivered. Case deferred to next hearing.")
    filename = f"hearing/fir_{fir_id}_next_hearing.docx"
    doc.save(filename)
    print(f"🗂️ Saved hearing summary to: {filename}")
