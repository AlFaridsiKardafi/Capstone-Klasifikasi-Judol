import re

def preprocess_text(text):

    text = str(text)

    text = text.lower()

    text = re.sub(r'http\S+', '', text)

    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    text = re.sub(r'\s+', ' ', text)

    return text.strip()
    # stemming sementara dimatikan
# text = stemmer.stem(text)

    return text.strip()