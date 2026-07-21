import pandas as pd
import joblib
from sklearn.svm import SVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

print("1. Membaca data hasil preprocessing...")
df = pd.read_csv('preprocessed_data_final.csv')
df = df.dropna(subset=['text_clean'])

print("2. Memuat model TF-IDF dari joblib...")
tfidf = joblib.load('tfidf_model.joblib')

print("3. Mengubah teks ke matriks TF-IDF...")
X = tfidf.transform(df['text_clean'])
y = df['label_encoded']

print("4. Membagi data latih dan data uji (80% latih, 20% uji)...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("5. Melatih model SVM...")
# Anda bisa mengubah parameter SVM di sini (misal kernel='rbf', C=1.0, dll)
model_svm = SVC(kernel='linear', random_state=42)
model_svm.fit(X_train, y_train)

print("6. Menguji model SVM...")
y_pred = model_svm.predict(X_test)

print("\n=== Hasil Evaluasi Model SVM ===")
print("Akurasi:", accuracy_score(y_test, y_pred))
print("\nLaporan Detail Klasifikasi:")
print(classification_report(y_test, y_pred))

# Menyimpan model SVM yang sudah dilatih agar bisa dipakai kapan saja
joblib.dump(model_svm, 'model_svm_terlatih.joblib')
print("\nModel SVM berhasil disimpan sebagai 'model_svm_terlatih.joblib'!")
