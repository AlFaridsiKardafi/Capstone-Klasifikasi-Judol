import joblib

from services.preprocessing import preprocess_text

svm_model = joblib.load("ml/svm_model.pkl")
tfidf = joblib.load("ml/tfidf.pkl")


def predict_comment(text):

    clean_text = preprocess_text(text)

    vector = tfidf.transform([clean_text])

    prediction = svm_model.predict(vector)

    return int(prediction[0])