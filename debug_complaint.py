import pandas as pd
import joblib
import numpy as np
from utils import preprocess_text

teks_input = """Tahun 2017 rumah saya yg menempati lahan dinas PU di bantaran kali diminta dikosongkan dan kami mengikuti itu karena sadar bukan hak kami dan itu program pemerintah meskipun kami sudah tinggal disana lebih dari 30 tahun namun kami tidak menuntut apa-apa bahkan uang kerohimanpun sama sekali tidak ada, bersama kami ada sekitar 10 rumah lain yang ikut dihancurkan.Kami sempat menanyakan dasar hukum terhadap hal tersebut dan mereka menunjukan bahwa itu sesuai dengan rencana tata kota yang harus membebaskan lahan di semua bantaran daerah aliran sungai.Artinya akan banyak sekali yang di tertibkan.Tapi setelah 3 tahun berlalu hal tersebut tidak terjadi, rumah yang lain tetap berdiri kokoh.Denga demikian hal tersebut telah mengingkari rencana tata kota yang di sosialissasikan dan terpenting rasa keadilan bagi kami yang juga sudah puluhan tahun menempati lahan tersebut."""

# 1. Preprocess
teks_clean = preprocess_text(teks_input)
print("=== TEKS HASIL PREPROCESSING ===")
print(teks_clean)

# Load models
tfidf = joblib.load('training/models/tfidf_model.joblib')
le = joblib.load('training/models/label_encoder.joblib')
svm = joblib.load('training/models/model_svm.joblib')

# 2. Vectorize
X = tfidf.transform([teks_clean])
pred_id = svm.predict(X)[0]
pred_label = le.inverse_transform([pred_id])[0]

print("\n=== HASIL PREDIKSI ===")
print("Prediksi Kategori:", pred_label)

# 3. Decision scores
scores = svm.decision_function(X)[0]
print("\n=== SKOR KEPUTUSAN UNTUK TIAP KATEGORI ===")
for i, class_id in enumerate(svm.classes_):
    label_name = le.inverse_transform([class_id])[0]
    print(f"- {label_name}: {scores[i]:.4f}")

# 4. Fitur kata yang ada dalam teks ini
words_in_text = teks_clean.split()
feature_names = tfidf.get_feature_names_out()

print("\n=== KATA-KATA YANG ADA DI VOCABULARY TF-IDF & SKORNYA ===")
if hasattr(svm, 'coef_'):
    coefs = svm.coef_.toarray() # shape (n_classes, n_features)
    for word in set(words_in_text):
        if word in feature_names:
            word_idx = np.where(feature_names == word)[0][0]
            tfidf_val = X[0, word_idx]
            print(f"\nKata: '{word}' (TF-IDF value: {tfidf_val:.4f})")
            for c_idx, class_id in enumerate(svm.classes_):
                label_name = le.inverse_transform([class_id])[0]
                weight = coefs[c_idx, word_idx]
                print(f"   -> [{label_name}]: weight = {weight:.4f} | total impact = {tfidf_val * weight:.4f}")

# 5. Cari di dataset SP4N LAPOR asli
df_span = pd.read_excel('SP4N LAPOR! co data 11062026.xlsx', header=5)
match = df_span[df_span['Isi Laporan Akhir'].astype(str).str.contains('2017 rumah saya', na=False)]
if not match.empty:
    print("\n=== DATA ASLI DI SP4N LAPOR ===")
    print("Judul Laporan  :", match.iloc[0]['Judul Laporan'])
    print("Kategori ASLI  :", match.iloc[0]['Kategori'])
