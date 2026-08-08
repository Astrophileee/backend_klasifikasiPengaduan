import pandas as pd
import numpy as np
import time
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from utils import preprocess_text

print("Memuat dataset...")
df1 = pd.read_excel('Dataset_Multiklasifikasi_PUTR_Cianjur_100.xlsx', header=2)
df1 = df1.dropna(subset=['Text Aduan'])
df1 = df1[['Text Aduan', 'Kategori']].rename(columns={'Text Aduan': 'text', 'Kategori': 'label'})

df2 = pd.read_excel('SP4N LAPOR! co data 11062026.xlsx', header=5)
df2 = df2.dropna(subset=['Isi Laporan Akhir', 'Kategori'])
df2['text'] = df2['Isi Laporan Akhir']
df2 = df2[['text', 'Kategori']].rename(columns={'Kategori': 'label'})

# Memuat Dataset Tambahan Balancing (jika ada)
if os.path.exists('Dataset_Tambahan_Balancing.xlsx'):
    df3 = pd.read_excel('Dataset_Tambahan_Balancing.xlsx')
    df3 = df3.dropna(subset=['Text Aduan'])
    df3 = df3[['Text Aduan', 'Kategori']].rename(columns={'Text Aduan': 'text', 'Kategori': 'label'})
    df = pd.concat([df1, df2, df3], ignore_index=True)
else:
    df = pd.concat([df1, df2], ignore_index=True)

print(f"Total data setelah digabung: {len(df)} baris")

print("Mulai proses cleaning, case folding, stopword removal, dan stemming...")
start_time = time.time()

cleaned_texts = []
for i, text in enumerate(df['text']):
    if (i + 1) % 50 == 0:
        print(f"Memproses baris {i + 1}/{len(df)}...")
    cleaned_texts.append(preprocess_text(text))

df['text_clean'] = cleaned_texts
print(f"Preprocessing teks selesai dalam {time.time() - start_time:.2f} detik")

# Standarisasi nama label
label_mapping = {
    'Bidang Pembangunan Jalan': 'bidang Jalan',
    'Bidang Preservasi Jalan': 'bidang Jalan',
    'Pembangunan Jalan / Preservasi Jalan': 'bidang Jalan',
    'Tata Ruang': 'Bidang Tata Ruang',
    'Bidang Tata Ruang': 'Bidang Tata Ruang',
    'SDA': 'Bidang Sumber Daya Air(SDA)',
    'Bidang Sumber Daya Air': 'Bidang Sumber Daya Air(SDA)',
    'Bidang Bina Konstruksi dan Teknik': 'bidang Bina Kontruksi dan Teknik(Binkon)',
    'Bukan PUTR': 'bukan pupr'
}

def standardize_label(label):
    label = str(label).strip()
    return label_mapping.get(label, label)

df['label'] = df['label'].apply(standardize_label)

# Melakukan Label Encoding
print("Melakukan Label Encoding...")
le = LabelEncoder()
df['label_encoded'] = le.fit_transform(df['label'].astype(str))

# Membuat folder models jika belum ada
os.makedirs('training/models', exist_ok=True)

mapping = dict(zip(le.classes_, le.transform(le.classes_)))
with open("training/models/label_mapping.txt", "w") as f:
    for k, v in mapping.items():
        f.write(f"{v}: {k}\n")

# Melakukan pembobotan TF-IDF pada teks yang sudah dibersihkan (menggunakan unigram & bigram)
print("Melakukan pembobotan TF-IDF (Unigram + Bigram)...")
tfidf = TfidfVectorizer(ngram_range=(1, 2), max_features=10000)
X_tfidf = tfidf.fit_transform(df['text_clean'])

# Menyimpan dataframe hasil preprocessing
df.to_csv('preprocessed_data_final.csv', index=False)
try:
    df.to_excel('preprocessed_data_final.xlsx', index=False)
except Exception as e:
    print("Gagal menyimpan ke excel:", e)

# Menyimpan model TF-IDF dan model Label Encoder menggunakan joblib ke folder training/models
joblib.dump(tfidf, 'training/models/tfidf_model.joblib')
joblib.dump(le, 'training/models/label_encoder.joblib')

print("Semua proses selesai! Data telah disimpan.")
print("Model TF-IDF dan Label Encoder disimpan ke training/models/")
