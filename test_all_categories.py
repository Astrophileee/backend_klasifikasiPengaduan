import joblib
from utils import preprocess_text

# Load models
tfidf = joblib.load('training/models/tfidf_model.joblib')
le = joblib.load('training/models/label_encoder.joblib')
svm = joblib.load('training/models/model_svm.joblib')

test_cases = [
    {
        "target": "bidang Bina Kontruksi dan Teknik(Binkon)",
        "teks": "Struktur jembatan di Ciranjang sudah goyang dan retak pada gelagar beton"
    },
    {
        "target": "Bidang Sumber Daya Air(SDA)",
        "teks": "Tanggul sungai jebol dan debit air irigasi ke persawahan warga tersumbat pendangkalan bendung"
    },
    {
        "target": "Bidang Tata Ruang",
        "teks": "Bangunan ruko ini melanggar garis sempadan bangunan GSB dan alih fungsi lahan RTH zonasi kota"
    },
    {
        "target": "bidang Jalan",
        "teks": "Jalan raya utama Cilaku penuh lubang besar yang dalam rawan kecelakaan pengendaran motor"
    },
    {
        "target": "bukan pupr",
        "teks": "Lampu penerangan jalan umum PJU mati total dan sampah menumpuk di pinggir jalan"
    }
]

print("=== PENGUJIAN CONTOH KALIMAT UNTUK SELURUH KATEGORI ===\n")

for i, test in enumerate(test_cases, 1):
    teks = test["teks"]
    teks_clean = preprocess_text(teks)
    X = tfidf.transform([teks_clean])
    pred_id = svm.predict(X)[0]
    pred_label = le.inverse_transform([pred_id])[0]
    
    print(f"Test #{i}")
    print(f"Target Kategori: {test['target']}")
    print(f"Teks Input     : \"{teks}\"")
    print(f"Teks Preprocess: \"{teks_clean}\"")
    print(f"Hasil Prediksi : {pred_label}")
    
    is_correct = "[ BENAR ]" if pred_label == test['target'] else "[ SALAH ]"
    print(f"Status         : {is_correct}")
    print("-" * 60)
