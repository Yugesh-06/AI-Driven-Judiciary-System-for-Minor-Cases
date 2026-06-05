import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("extracted_firs_labeled.csv")

# Filter Minor cases and explode IPC sections
minor_df = df[df["label"] == "Minor"]
minor_df["ipc_sections"] = minor_df["ipc_sections"].fillna("").str.split(", ")
df_ipc = minor_df.explode("ipc_sections")

# Count frequency
ipc_counts = df_ipc["ipc_sections"].value_counts()

# Plot
plt.figure(figsize=(8, 5))
sns.barplot(x=ipc_counts.index, y=ipc_counts.values, palette="Blues")
plt.title("📘 IPC Sections in Minor FIRs")
plt.xlabel("IPC Section")
plt.ylabel("Occurrences")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
# Explode locations
minor_df["locations"] = minor_df["locations"].fillna("").str.split(", ")
df_loc = minor_df.explode("locations")

# Count
loc_counts = df_loc["locations"].value_counts()

# Plot
plt.figure(figsize=(8, 5))
sns.barplot(x=loc_counts.index, y=loc_counts.values, palette="Greens")
plt.title("📍 Minor FIRs by Location")
plt.xlabel("Location")
plt.ylabel("Number of FIRs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
minor_df["persons"] = minor_df["persons"].fillna("").str.replace("##", "").str.strip().str.split(", ")
df_person = minor_df.explode("persons")

person_counts = df_person["persons"].value_counts()

# Plot top 5
plt.figure(figsize=(8, 5))
sns.barplot(x=person_counts.index[:5], y=person_counts.values[:5], palette="OrRd")
plt.title("👤 Top Persons in Minor FIRs")
plt.xlabel("Person")
plt.ylabel("Mentions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
