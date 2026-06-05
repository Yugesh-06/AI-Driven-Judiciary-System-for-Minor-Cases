import pandas as pd
import matplotlib.pyplot as plt

# Load training data
df = pd.read_csv("fir_ml_training.csv")

# 📈 Count of each outcome
outcome_counts = df["outcome"].value_counts()

# 🔍 Plot as bar chart
plt.figure(figsize=(8, 5))
outcome_counts.plot(kind="bar", color="skyblue", edgecolor="black")

plt.title("📊 Frequency of Suggested Outcomes in FIR Training Data")
plt.xlabel("Outcome")
plt.ylabel("Number of FIRs")
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
