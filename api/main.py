from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
import sys
import numpy as np
from typing import Dict

# Tambahkan parent directory ke sys.path agar bisa import utils.py
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(base_dir)

from utils import preprocess_text

app = FastAPI(title="API Klasifikasi Pengaduan PUPR")

# Load model saat server mulai
model_dir = os.path.join(base_dir, 'training', 'models')
print("Memuat model-model dari", model_dir)
tfidf = joblib.load(os.path.join(model_dir, 'tfidf_model.joblib'))
le = joblib.load(os.path.join(model_dir, 'label_encoder.joblib'))
svm_model = joblib.load(os.path.join(model_dir, 'model_svm.joblib'))
print("Model berhasil dimuat!")


def softmax(x: np.ndarray) -> np.ndarray:
    """Konversi decision scores ke probabilitas menggunakan softmax."""
    e_x = np.exp(x - np.max(x))
    return e_x / e_x.sum()


class PengaduanRequest(BaseModel):
    teks: str

class PrediksiResponse(BaseModel):
    teks_asli: str
    teks_bersih: str
    kategori_id: int
    kategori_label: str
    confidence_score: float
    semua_skor: Dict[str, float]


@app.post("/predict", response_model=PrediksiResponse)
def predict_kategori(req: PengaduanRequest):
    # 1. Preprocessing teks baru
    teks_bersih = preprocess_text(req.teks)

    # 2. Ekstraksi fitur menggunakan TF-IDF
    fitur = tfidf.transform([teks_bersih])

    # 3. Prediksi menggunakan SVM
    prediksi_id = svm_model.predict(fitur)[0]

    # 4. Decode label dari numerik ke teks kategori
    prediksi_label = le.inverse_transform([prediksi_id])[0]

    # 5. Hitung confidence score menggunakan decision_function + softmax
    decision_scores = svm_model.decision_function(fitur)[0]

    # Jika binary (1 kelas), bungkus jadi array; multi-kelas sudah array
    if decision_scores.ndim == 0:
        decision_scores = np.array([decision_scores])

    proba = softmax(decision_scores)

    # Map setiap kelas ke probabilitasnya
    semua_label = le.inverse_transform(svm_model.classes_)
    semua_skor = {
        str(label): round(float(prob), 4)
        for label, prob in zip(semua_label, proba)
    }

    # Confidence score untuk kategori terprediksi
    confidence = float(proba[list(svm_model.classes_).index(prediksi_id)])

    return PrediksiResponse(
        teks_asli=req.teks,
        teks_bersih=teks_bersih,
        kategori_id=int(prediksi_id),
        kategori_label=prediksi_label,
        confidence_score=round(confidence, 4),
        semua_skor=semua_skor,
    )
