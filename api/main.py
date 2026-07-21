from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
import sys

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

class PengaduanRequest(BaseModel):
    teks: str

class PrediksiResponse(BaseModel):
    teks_asli: str
    teks_bersih: str
    kategori_id: int
    kategori_label: str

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
    
    return PrediksiResponse(
        teks_asli=req.teks,
        teks_bersih=teks_bersih,
        kategori_id=int(prediksi_id),
        kategori_label=prediksi_label
    )
