import pickle
import joblib

# Load dari pickle lama
with open('tfidf_model.pkl', 'rb') as f:
    tfidf = pickle.load(f)

with open('label_encoder.pkl', 'rb') as f:
    le = pickle.load(f)

# Simpan ulang menggunakan joblib
joblib.dump(tfidf, 'tfidf_model.joblib')
joblib.dump(le, 'label_encoder.joblib')
print("Konversi dari .pkl ke .joblib berhasil!")
