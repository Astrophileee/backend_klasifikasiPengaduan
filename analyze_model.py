import pandas as pd
import joblib
import numpy as np

# Load Data
df = pd.read_csv('preprocessed_data_final.csv')
print("=== Distribusi Data per Kategori ===")
print(df['label'].value_counts())

# Load Model
tfidf = joblib.load('training/models/tfidf_model.joblib')
le = joblib.load('training/models/label_encoder.joblib')
svm = joblib.load('training/models/model_svm.joblib')

print("\n=== Kata Kunci Utama (Top 10) Tiap Kategori ===")
# Get feature names (words)
feature_names = np.array(tfidf.get_feature_names_out())

# SVM coefficients (for linear kernel)
# svm.coef_ is a sparse matrix of shape (n_classes, n_features) if multiclass OneVsRest
if hasattr(svm, 'coef_'):
    coefs = svm.coef_.toarray()
    for i, class_name in enumerate(svm.classes_):
        # class_name is the encoded ID. Let's decode it.
        label_text = le.inverse_transform([class_name])[0]
        # Get top 10 positive coefficients for this class
        top_indices = np.argsort(coefs[i])[-10:][::-1]
        top_words = feature_names[top_indices]
        print(f"[{label_text}]: {', '.join(top_words)}")
else:
    print("Model bukan linear, tidak bisa melihat koefisien secara langsung.")

# Uji kalimat
test_text = "struktur jembatan di ciranjang sudah goyang"
from utils import preprocess_text
bersih = preprocess_text(test_text)
print("\n=== Hasil Analisis Kalimat Uji ===")
print(f"Kalimat asli: {test_text}")
print(f"Kalimat bersih: {bersih}")

# Transform
X_test = tfidf.transform([bersih])
pred_id = svm.predict(X_test)[0]
print(f"Prediksi Kategori: {le.inverse_transform([pred_id])[0]}")

# Mari kita lihat skor tiap kelas untuk kalimat ini
decision_func = svm.decision_function(X_test)[0]
print("\nSkor SVM (semakin tinggi semakin cocok):")
for class_id, score in enumerate(decision_func):
    print(f"- {le.inverse_transform([svm.classes_[class_id]])[0]}: {score:.4f}")
