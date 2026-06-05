import pandas as pd

# ⚖️ Realistic FIR training samples
data = [
    {"fir_id": 1, "IPC_279": 1, "IPC_504": 1, "IPC_506": 0, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Warning issued"},
    {"fir_id": 2, "IPC_279": 1, "IPC_504": 0, "IPC_506": 1, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Community service"},
    {"fir_id": 3, "IPC_279": 1, "IPC_504": 0, "IPC_506": 0, "IPC_427": 1, "escalation_confirmed": 0, "outcome": "₹1000 fine"},
    {"fir_id": 4, "IPC_279": 0, "IPC_504": 1, "IPC_506": 1, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Counseling advised"},
    {"fir_id": 5, "IPC_279": 0, "IPC_504": 0, "IPC_506": 1, "IPC_427": 0, "escalation_confirmed": 0, "outcome": "No action taken"},
    {"fir_id": 6, "IPC_279": 1, "IPC_504": 1, "IPC_506": 0, "IPC_427": 1, "escalation_confirmed": 1, "outcome": "₹1200 fine"},
    {"fir_id": 7, "IPC_279": 0, "IPC_504": 1, "IPC_506": 1, "IPC_427": 1, "escalation_confirmed": 1, "outcome": "Community service"},
    {"fir_id": 8, "IPC_279": 1, "IPC_504": 1, "IPC_506": 1, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Warning issued"},
    {"fir_id": 9, "IPC_279": 0, "IPC_504": 0, "IPC_506": 0, "IPC_427": 1, "escalation_confirmed": 0, "outcome": "₹1500 fine"},
    {"fir_id": 10, "IPC_279": 1, "IPC_504": 0, "IPC_506": 1, "IPC_427": 1, "escalation_confirmed": 1, "outcome": "Community service"},
    {"fir_id": 11, "IPC_279": 0, "IPC_504": 1, "IPC_506": 0, "IPC_427": 0, "escalation_confirmed": 0, "outcome": "Warning issued"},
    {"fir_id": 12, "IPC_279": 1, "IPC_504": 1, "IPC_506": 1, "IPC_427": 1, "escalation_confirmed": 1, "outcome": "Community service"},
    {"fir_id": 13, "IPC_279": 0, "IPC_504": 1, "IPC_506": 0, "IPC_427": 1, "escalation_confirmed": 1, "outcome": "₹2000 fine"},
    {"fir_id": 14, "IPC_279": 0, "IPC_504": 0, "IPC_506": 1, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Counseling advised"},
    {"fir_id": 15, "IPC_279": 1, "IPC_504": 1, "IPC_506": 0, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Warning issued"},
    {"fir_id": 16, "IPC_279": 1, "IPC_504": 0, "IPC_506": 0, "IPC_427": 1, "escalation_confirmed": 0, "outcome": "₹1000 fine"},
    {"fir_id": 17, "IPC_279": 0, "IPC_504": 0, "IPC_506": 0, "IPC_427": 1, "escalation_confirmed": 0, "outcome": "No action taken"},
    {"fir_id": 18, "IPC_279": 0, "IPC_504": 1, "IPC_506": 0, "IPC_427": 0, "escalation_confirmed": 1, "outcome": "Counseling advised"},
    {"fir_id": 19, "IPC_279": 1, "IPC_504": 0, "IPC_506": 0, "IPC_427": 0, "escalation_confirmed": 0, "outcome": "₹500 fine"},
    {"fir_id": 20, "IPC_279": 1, "IPC_504": 1, "IPC_506": 1, "IPC_427": 1, "escalation_confirmed": 1, "outcome": "Community service"}
]

df = pd.DataFrame(data)
df.to_csv("fir_ml_training.csv", index=False)
print("✅ Training CSV generated: fir_ml_training.csv")
