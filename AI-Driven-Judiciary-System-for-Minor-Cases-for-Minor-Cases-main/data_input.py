import pandas as pd

# Sample judgments data
data = [
    {"precedent_id": "J001", "ipc_sections": "IPC Section 506", "outcome": "Warning issued",
     "summary": "The accused verbally threatened the victim without physical harm."},
    {"precedent_id": "J002", "ipc_sections": "IPC Section 279", "outcome": "₹500 fine imposed",
     "summary": "Rash driving caused minor damage but no injuries."},
    {"precedent_id": "J003", "ipc_sections": "IPC Section 504", "outcome": "Community service",
     "summary": "Verbal abuse escalated in public causing disruption."},
    {"precedent_id": "J004", "ipc_sections": "IPC Section 427", "outcome": "₹1000 fine",
     "summary": "Intentional damage to private property during an altercation."},
    {"precedent_id": "J005", "ipc_sections": "IPC Section 279, IPC Section 504", "outcome": "Warning issued",
     "summary": "Minor vehicle contact and verbal altercation resolved peacefully."},
    {"precedent_id": "J006", "ipc_sections": "IPC Section 506, IPC Section 504", "outcome": "No action taken",
     "summary": "No corroborating evidence despite complaint of verbal intimidation."},
    {"precedent_id": "J007", "ipc_sections": "IPC Section 427", "outcome": "₹1500 fine",
     "summary": "Repeat offense involving deliberate smashing of public property."},
    {"precedent_id": "J008", "ipc_sections": "IPC Section 504", "outcome": "Counseling advised",
     "summary": "First-time verbal abuse in domestic setting. Counseling recommended."},
    {"precedent_id": "J009", "ipc_sections": "IPC Section 279, IPC Section 427", "outcome": "₹1200 fine",
     "summary": "Rash driving led to scooter crash and damaged storefront."},
    {"precedent_id": "J010", "ipc_sections": "IPC Section 506", "outcome": "Community service",
     "summary": "Threatening behavior in school dispute resolved via service hours."}
]

# Create DataFrame and save as CSV
df = pd.DataFrame(data)
df.to_csv("judgments.csv", index=False)
