from sklearn.metrics import classification_report
import numpy as np

report_dict = classification_report(y_test, y_pred, output_dict=True)
class_names = label_encoder.classes_
accuracies = [report_dict[name]["precision"] for name in class_names]

plt.figure(figsize=(10,5))
plt.bar(class_names, accuracies, color="cornflowerblue")
plt.ylabel("Precision Score")
plt.title("📊 Per-Class Precision – FIR Judgment Classifier")
plt.xticks(rotation=45)
plt.ylim(0, 1)
plt.grid(axis='y')
plt.tight_layout()
plt.show()
