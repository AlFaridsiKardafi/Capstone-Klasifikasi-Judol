import pandas as pd

from preprocessing import preprocess_text

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
import json


df = pd.read_csv("dataset/data_komentar_judol.csv")

# Ambil kolom yang dipakai
df = df[['komentar', 'label']]

# Preprocessing
df['clean_text'] = df['komentar'].apply(preprocess_text)
print(df[['komentar','clean_text']].head())

# TF-IDF
tfidf = TfidfVectorizer(max_features=5000)

X = tfidf.fit_transform(df['clean_text'])

y = df['label']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
svm_model = LinearSVC()

svm_model.fit(X_train, y_train)

y_pred_svm = svm_model.predict(X_test)

svm_accuracy = accuracy_score(y_test, y_pred_svm)

print()
print(f"Akurasi SVM : {svm_accuracy*100:.2f}%")

print("X Train :", X_train.shape)
print("X Test :", X_test.shape)

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

y_pred_rf = rf_model.predict(X_test)

rf_accuracy = accuracy_score(y_test, y_pred_rf)

print(f"Akurasi RF : {rf_accuracy*100:.2f}%")
print("\n===== SVM =====")
print(classification_report(y_test, y_pred_svm))
report = classification_report(
    y_test,
    y_pred_svm,
    output_dict=True
)

print("\n===== RANDOM FOREST =====")
print(classification_report(y_test, y_pred_rf))

cm = confusion_matrix(y_test, y_pred_svm)

confusion = {
    "tn": int(cm[0][0]),
    "fp": int(cm[0][1]),
    "fn": int(cm[1][0]),
    "tp": int(cm[1][1])
}

# SIMPAN MODEL
import joblib
import os

os.makedirs("ml", exist_ok=True)

joblib.dump(svm_model, "ml/svm_model.pkl")
joblib.dump(rf_model, "ml/rf_model.pkl")
joblib.dump(tfidf, "ml/tfidf.pkl")
rf_report = classification_report(
    y_test,
    y_pred_rf,
    output_dict=True
)

evaluation = {

    "svm": {

        "accuracy": round(svm_accuracy * 100, 2),

        "non_judi": report["0"],

        "judi_online": report["1"],

        "macro_avg": report["macro avg"],

        "weighted_avg": report["weighted avg"]

    },

    "random_forest": {

        "accuracy": round(rf_accuracy * 100, 2),

        "non_judi": rf_report["0"],

        "judi_online": rf_report["1"],

        "macro_avg": rf_report["macro avg"],

        "weighted_avg": rf_report["weighted avg"]

    }

}

with open("ml/evaluation.json", "w") as f:

    json.dump(
        evaluation,
        f,
        indent=4
    )

with open("ml/confusion_matrix.json", "w") as f:

    json.dump(
        confusion,
        f,
        indent=4
    )

print("\nModel berhasil disimpan yesss!")