import json
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

# Membaca file JSON
with open("ml/confusion_matrix.json", "r") as f:
    data = json.load(f)

# Menyusun confusion matrix
cm = np.array([
    [data["tn"], data["fp"]],
    [data["fn"], data["tp"]]
])

# Membuat visualisasi
disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Non Judi", "Judi Online"]
)

fig, ax = plt.subplots(figsize=(6,6))
disp.plot(cmap="Blues", values_format="d", ax=ax, colorbar=False)

plt.title("Confusion Matrix Support Vector Machine")

plt.tight_layout()

plt.savefig("confusion_matrix.png", dpi=300)

plt.show()

print("Berhasil membuat confusion_matrix.png")