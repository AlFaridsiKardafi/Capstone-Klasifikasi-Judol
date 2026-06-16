import pandas as pd

from preprocessing import preprocess_text

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.svm import LinearSVC
from sklearn.metrics import accuracy_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report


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

print("\n===== RANDOM FOREST =====")
print(classification_report(y_test, y_pred_rf))

# SIMPAN MODEL
import joblib
import os

os.makedirs("ml", exist_ok=True)

joblib.dump(svm_model, "ml/svm_model.pkl")
joblib.dump(rf_model, "ml/rf_model.pkl")
joblib.dump(tfidf, "ml/tfidf.pkl")

print("\nModel berhasil disimpan yesss!")