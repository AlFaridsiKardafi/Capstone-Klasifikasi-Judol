import matplotlib.pyplot as plt
import numpy as np

# ==========================
# DATA HASIL EVALUASI
# ==========================

metrics = ["Accuracy", "Precision", "Recall", "F1-Score"]

svm = [96.14, 96.14, 96.14, 96.13]
rf  = [95.01, 95.01, 95.01, 95.01]

# ==========================
# MEMBUAT GRAFIK
# ==========================

x = np.arange(len(metrics))
width = 0.35

plt.figure(figsize=(10,6))

bars1 = plt.bar(x - width/2, svm, width, label="Support Vector Machine")
bars2 = plt.bar(x + width/2, rf, width, label="Random Forest")

# Judul
plt.title(
    "Perbandingan Kinerja Model Support Vector Machine dan Random Forest",
    fontsize=15,
    fontweight="bold"
)

# Sumbu
plt.xlabel("Metrik Evaluasi", fontsize=11)
plt.ylabel("Nilai (%)", fontsize=11)

plt.xticks(x, metrics)
plt.yticks(np.arange(90, 101, 1))
plt.ylim(90, 100)

# Grid agar mudah dibaca
plt.grid(axis='y', linestyle='--', alpha=0.4)

# Legend
plt.legend()

# Menampilkan nilai di atas batang
for bar in bars1:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.12,
        f"{height:.2f}%",
        ha='center',
        fontsize=9
    )

for bar in bars2:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height + 0.12,
        f"{height:.2f}%",
        ha='center',
        fontsize=9
    )

plt.tight_layout()

plt.savefig(
    "grafik_perbandingan_model.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Berhasil membuat grafik_perbandingan_model.png")