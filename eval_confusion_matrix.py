import pandas as pd
import numpy as np
import joblib
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score
from sklearn.model_selection import train_test_split
import os

# Set encoding konsol jika di Windows
import sys
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

# Load models & encoder
model_dir = 'training/models'
tfidf = joblib.load(os.path.join(model_dir, 'tfidf_model.joblib'))
le = joblib.load(os.path.join(model_dir, 'label_encoder.joblib'))
svm_model = joblib.load(os.path.join(model_dir, 'model_svm.joblib'))

# Load Preprocessed Data (1130 data)
data_path = 'preprocessed_data_final.csv'
df = pd.read_csv(data_path).dropna(subset=['text_clean'])

X = tfidf.transform(df['text_clean'])
y = df['label_encoded']

# Split data (20% data uji, sama seperti train.py)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Predict
y_pred = svm_model.predict(X_test)

class_names = le.classes_
n_classes = len(class_names)

# Hitung Confusion Matrix 5x5
cm = confusion_matrix(y_test, y_pred)

print("=" * 80)
print("             EVALUASI MODEL SVM & ANALISIS CONFUSION MATRIX            ")
print("=" * 80)

print(f"\n[1] TOTAL DATA TEST: {len(y_test)} sampel")
print(f"[2] AKURASI KESELURUHAN: {accuracy_score(y_test, y_pred) * 100:.2f}%\n")

# Tampilkan Tabel Confusion Matrix 5x5
print("=" * 80)
print("TABEL CONFUSION MATRIX (5x5):")
print("=" * 80)
header = f"{'Aktual / Prediksi':<40} | " + " | ".join([f"C{i}" for i in range(n_classes)])
print(header)
print("-" * 80)

for i, label in enumerate(class_names):
    row_str = " | ".join([f"{cm[i, j]:2d}" for j in range(n_classes)])
    print(f"C{i}: {label[:36]:<36} | {row_str}")

print("-" * 80)
print("Keterangan Kelas:")
for i, label in enumerate(class_names):
    print(f"  C{i} = {label}")

print("\n" + "=" * 80)
print("ANALISIS DETAIL PER KELAS (TP, TN, FP, FN, PRECISION, RECALL, SPECIFICITY, F1)")
print("=" * 80)

total_tp = 0
total_tn = 0
total_fp = 0
total_fn = 0

stats_list = []

for i, label in enumerate(class_names):
    # Calculations One-vs-Rest for Class i
    tp = cm[i, i]
    fn = np.sum(cm[i, :]) - tp
    fp = np.sum(cm[:, i]) - tp
    tn = np.sum(cm) - (tp + fp + fn)
    
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    specificity = tn / (tn + fp) if (tn + fp) > 0 else 0.0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    total_tp += tp
    total_tn += tn
    total_fp += fp
    total_fn += fn
    
    stats_list.append({
        'Kelas': f"C{i} ({label})",
        'TP': tp,
        'TN': tn,
        'FP': fp,
        'FN': fn,
        'Precision': precision,
        'Recall': recall,
        'Specificity': specificity,
        'F1-Score': f1
    })
    
    print(f"\n▶ KATEGORI C{i}: [{label}]")
    print(f"   ├─ True Positive  (TP) : {tp:<4} (Data {label} yang BENAR diprediksi sebagai {label})")
    print(f"   ├─ True Negative  (TN) : {tn:<4} (Data BUKAN {label} yang BENAR diprediksi BUKAN {label})")
    print(f"   ├─ False Positive (FP) : {fp:<4} (Data BUKAN {label} tapi SALAH diprediksi sebagai {label})")
    print(f"   └─ False Negative (FN) : {fn:<4} (Data {label} tapi SALAH diprediksi sebagai kategori LAIN)")
    print(f"   -----------------------------------------------------------------------")
    print(f"   Presisi (Precision)    : {precision * 100:.2f}%")
    print(f"   Sensitivitas (Recall)  : {recall * 100:.2f}%")
    print(f"   Spesifisitas           : {specificity * 100:.2f}%")
    print(f"   F1-Score               : {f1 * 100:.2f}%")

# Summary Table
print("\n" + "=" * 80)
print("RINGKASAN METRIK PER KELAS (TABEL REKAPITULASI):")
print("=" * 80)
df_stats = pd.DataFrame(stats_list)
print(f"{'Kategori':<40} | {'TP':<3} | {'TN':<3} | {'FP':<3} | {'FN':<3} | {'Prec (%)':<8} | {'Rec (%)':<8} | {'F1 (%)':<8}")
print("-" * 95)
for idx, row in df_stats.iterrows():
    print(f"{row['Kelas'][:39]:<40} | {row['TP']:<3} | {row['TN']:<3} | {row['FP']:<3} | {row['FN']:<3} | {row['Precision']*100:<8.2f} | {row['Recall']*100:<8.2f} | {row['F1-Score']*100:<8.2f}")
print("-" * 95)

# Overall Averages
macro_prec = np.mean(df_stats['Precision'])
macro_rec = np.mean(df_stats['Recall'])
macro_f1 = np.mean(df_stats['F1-Score'])

print(f"\n▶ RATA-RATA MACRO (MACRO AVERAGE):")
print(f"   ├─ Macro Precision   : {macro_prec * 100:.2f}%")
print(f"   ├─ Macro Recall      : {macro_rec * 100:.2f}%")
print(f"   └─ Macro F1-Score    : {macro_f1 * 100:.2f}%")

print("=" * 80)
print("Evaluasi Selesai!")
