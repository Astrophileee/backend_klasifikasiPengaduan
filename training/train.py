import pandas as pd
import joblib
import os
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

# Pastikan working directory benar saat membaca file
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(base_dir, 'preprocessed_data_final.csv')
model_dir = os.path.join(base_dir, 'training', 'models')

print("1. Membaca data hasil preprocessing...")
df = pd.read_csv(data_path)
df = df.dropna(subset=['text_clean'])

print("2. Memuat model TF-IDF dari joblib...")
tfidf = joblib.load(os.path.join(model_dir, 'tfidf_model.joblib'))

print("3. Mengubah teks ke matriks TF-IDF...")
X = tfidf.transform(df['text_clean'])
y = df['label_encoded']

print("4. Membagi data latih dan data uji (80% latih, 20% uji)...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("5. Melatih model SVM...")
model_svm = SVC(kernel='linear', class_weight='balanced', random_state=42)
model_svm.fit(X_train, y_train)

print("6. Menguji model SVM...")
y_pred = model_svm.predict(X_test)

print("\n=== Hasil Evaluasi Model SVM ===")
print("Akurasi:", accuracy_score(y_test, y_pred))
print("\nLaporan Detail Klasifikasi:")
print(classification_report(y_test, y_pred))

# Menyimpan model SVM
svm_path = os.path.join(model_dir, 'model_svm.joblib')
joblib.dump(model_svm, svm_path)
print(f"\nModel SVM berhasil disimpan di {svm_path}!")
