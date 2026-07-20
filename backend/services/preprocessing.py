import re


# ===========================
# Kamus Normalisasi
# ===========================

normalisasi = {

    "gacorr": "gacor",
    "gacorrr": "gacor",
    "gacorrrrr": "gacor",

    "maxxxwin": "maxwin",
    "maxxwin": "maxwin",

    "depo": "deposit",
    "depoo": "deposit",
    "depooo": "deposit",

    "wdd": "wd",
    "wddd": "wd",
    "wdddd": "wd",

    "judoll": "judi",
    "judol": "judi"

}


def preprocess_text(text):

    text = str(text)

    text = text.lower()

    # hapus url
    text = re.sub(r'http\S+', '', text)

    # hapus karakter selain huruf
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)

    # hilangkan huruf yang terlalu banyak
    # contoh:
    # gacorrrr -> gacorr
    # baguuuus -> baguus

    text = re.sub(r'(.)\1{2,}', r'\1\1', text)

    # normalisasi

    kata = text.split()

    hasil = []

    for k in kata:

        hasil.append(

            normalisasi.get(k, k)

        )

    text = " ".join(hasil)

    # hapus spasi berlebih

    text = re.sub(r'\s+', ' ', text)

    return text.strip()