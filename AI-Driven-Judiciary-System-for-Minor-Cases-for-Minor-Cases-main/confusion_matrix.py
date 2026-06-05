from sklearn.metrics import ConfusionMatrixDisplay
import matplotlib.pyplot as plt

label_encoder = LabelEncoder().fit(df["outcome"])

# Plot confusion matrix
ConfusionMatrixDisplay.from_estimator(
    model,
    X_test,
    y_test,
    display_labels=label_encoder.classes_,
    cmap="Blues",
    xticks_rotation=45
)
plt.title("⚖️ Confusion Matrix – FIR Judgment Prediction")
plt.tight_layout()
plt.show()
