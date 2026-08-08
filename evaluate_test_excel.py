import pandas as pd
import joblib
from utils import preprocess_text

# Load models
tfidf = joblib.load('training/models/tfidf_model.joblib')
le = joblib.load('training/models/label_encoder.joblib')
svm = joblib.load('training/models/model_svm.joblib')

# Load test dataset
df_test = pd.read_csv('Data_Uji_Pengaduan.csv')

pred_labels = []
statuses = []

for idx, row in df_test.iterrows():
    text = row['Text Aduan']
    target = row['Kategori Target']
    
    text_clean = preprocess_text(text)
    X = tfidf.transform([text_clean])
    pred_id = svm.predict(X)[0]
    pred_label = le.inverse_transform([pred_id])[0]
    
    pred_labels.append(pred_label)
    status = "BENAR" if pred_label == target else "SALAH"
    statuses.append(status)

df_test['Hasil Prediksi Model'] = pred_labels
df_test['Status Prediksi'] = statuses

# Save evaluated file
df_test.to_csv('Data_Uji_Pengaduan_Hasil.csv', index=False)

with pd.ExcelWriter('Data_Uji_Pengaduan_Hasil.xlsx', engine='openpyxl') as writer:
    df_test.to_excel(writer, sheet_name="Hasil Evaluasi Model", index=False)

correct_count = (df_test['Status Prediksi'] == "BENAR").sum()
total_count = len(df_test)
accuracy = (correct_count / total_count) * 100

print("\n=== EVALUASI DATA UJI INDEPENDEN ===")
print(f"Total Data Uji  : {total_count} sampel")
print(f"Prediksi Benar  : {correct_count}")
print(f"Akurasi Model   : {accuracy:.2f}%")

print("\nRincian per Kategori:")
print(pd.crosstab(df_test['Kategori Target'], df_test['Status Prediksi']))
