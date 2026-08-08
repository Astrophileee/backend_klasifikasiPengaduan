import pandas as pd

# Data Uji Baru & Segar untuk Masing-masing Bidang (Belum ada di data latih)

binkon_test = [
    "Dinding penahan struktur jembatan utama retak bergelombang dan rawan patah.",
    "Mohon tim bina konstruksi audit kelaikan mutu beton dan fondasi gedung posyandu.",
    "Penyangga rangka baja jembatan di Ciranjang miring dan bautnya banyak yang lepas.",
    "Kualitas material cor semen pada konstruksi turap tebing tidak sesuai spesifikasi teknis.",
    "Hasil uji lab sampel beton proyek gedung olah raga diduga di bawah standar K3 konstruksi.",
    "Pondasi tiang pancang jembatan penyeberangan ambles 10 cm butuh analisis teknis.",
    "Pengawasan kelaikan fisik struktur bangunan puskesmas kecamatan mohon ditingkatkan.",
    "Retakan struktural pada balok penopang atap pasar desa sangat membahayakan pedagang.",
    "Sertifikasi keahlian teknis tenaga kerja pelaksana proyek konstruksi dinas harus diperketat.",
    "Audit keselamatan struktur bangunan tua dan jembatan gantung pasca gempa bumi."
]

sda_test = [
    "Debit air irigasi ke sawah warga mampet total akibat selokan induk tertutup tanah longsor.",
    "Tanggul penahan luapan sungai jebol dihantam arus deras, air merendam rumah warga.",
    "Pintu air bendungan di wilayah Sukanagara rusak macet tidak bisa diputar roda giginya.",
    "Pendangkalan sedimentasi lumpur di bendung sekunder membuat air meluap saat hujan deras.",
    "Dinding kirmir penahan aliran sungai ambrol tergerus erosi air musim hujan.",
    "Saluran irigasi primer retak dan mengalami kebocoran air di sepanjang jalur pertanian.",
    "Pengerukan lumpur dan sampah yang menyumbat di cekdam penampung air sungai Cibalagung.",
    "Pompa air irigasi bantuan pemerintah mati total, puluhan hektar sawah terancam kekeringan.",
    "Pemasangan bronjong batu kali penahan tebing sungai untuk mencegah erosi tanah warga.",
    "Pelimpah air bendungan (spillway) pecah dan berisiko memicu banjir di pemukiman hilir."
]

tataruang_test = [
    "Pembangunan gedung ruko ini melanggar garis sempadan bangunan GSB dan memakan trotoar.",
    "Alih fungsi lahan hijau RTH menjadi bangunan minimarket tanpa izin rekomendasi tata ruang.",
    "Pendirian pabrik industri di dekat permukiman warga melanggar aturan zonasi Perda RTRW.",
    "Papan reklame baliho raksasa berdiri di taman kota tanpa izin peruntukan pemanfaatan ruang.",
    "Bangunan tembok pagar tinggi menutup akses lorong fasilitas umum antar kampung.",
    "Penertiban deretan lapak jualan liar yang berdiri di atas sempadan sungai dan jalur hijau.",
    "Pengembangan kompleks perumahan swasta tidak menyediakan lahan RTH dan pemakaman umum.",
    "Penyertolan lahan fasos fasum pemerintah oleh gudang swasta yang melanggar zonasi kota.",
    "Penyegelan bangunan komersial yang tidak memiliki Dokumen Informasi Kesesuaian Tata Ruang.",
    "Menara BTS telekomunikasi didirikan dekat rumah warga tanpa izin peruntukan ruang KKPR."
]

jalan_test = [
    "Jalan raya utama Cilaku penuh lubang besar yang dalam dan sangat rawan kecelakaan motor.",
    "Kondisi aspal jalan di jalur lingkar selatan bergelombang dan mengelupas parah.",
    "Tambal sulam jalan rusak di kecamatan Warungkondang terkesan asal-asalan dan cepat hancur.",
    "Jalan kabupaten penghubung antar desa ambles sebagian karena longsor tebing samping.",
    "Kerusakan badan jalan utama memicu debu tebal saat kering dan lumpur licin saat hujan.",
    "Mohon perbaikan dan pengaspalan ulang jalan raya Cipanas s.d Sukaresmi yang berlubang.",
    "Jalan rintis kawasan wisata tidak bisa dilalui kendaraan roda empat karena rusak berat.",
    "Genangan air di jalan raya akibat tidak adanya drainase tepi jalan merusak struktur aspal.",
    "Peningkatan struktur pengerasan badan jalan baru di kecamatan Leles mangkrak ditinggal pekerja.",
    "Akses jalan utama antar kecamatan rusak parah belum pernah diperbaiki selama 5 tahun."
]

bukanpupr_test = [
    "Lampu penerangan jalan umum PJU di sepanjang jalan gang kampung mati total saat malam.",
    "Penumpukan sampah liar di tepi jalan menimbulkan bau busuk dan lalat di permukiman.",
    "Pengurusan e-KTP dan Kartu Keluarga di kantor Dinas Dukcapil sangat lama dan antrean membludak.",
    "Pencairan bantuan sosial PKH dan BLT untuk warga miskin tidak kunjung didistribusikan.",
    "Penertiban pedagang kaki lima PKL yang memakan bahu jalan oleh Satpol PP.",
    "Lampu lalu lintas traffic light di perempatan jalan padam membuat arus kendaraan macet parah.",
    "Pelayanan medis dan ketersediaan obat di Puskesmas terkesan lambat dan petugas kurang ramah.",
    "Pungutan liar pungli tarif parkir oleh oknum jukir tidak resmi di area pasar tradisional.",
    "Jadwal pengangkutan truk sampah mingguan oleh dinas kebersihan sering terlambat 3 hari.",
    "Penanganan sarang tawon vespa dan sarang ular di rumah penduduk oleh petugas Damkar."
]

# Buat DataFrameGabungan
all_data = []

def append_to_list(data_list, label_name):
    for i, text in enumerate(data_list, 1):
        all_data.append({
            "Text Aduan": text,
            "Kategori Target": label_name
        })

append_to_list(binkon_test, "bidang Bina Kontruksi dan Teknik(Binkon)")
append_to_list(sda_test, "Bidang Sumber Daya Air(SDA)")
append_to_list(tataruang_test, "Bidang Tata Ruang")
append_to_list(jalan_test, "bidang Jalan")
append_to_list(bukanpupr_test, "bukan pupr")

df_all = pd.DataFrame(all_data)

# Simpan ke file Excel dengan Multiple Sheet & File Gabungan
excel_path = "Data_Uji_Pengaduan.xlsx"
csv_path = "Data_Uji_Pengaduan.csv"

with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
    # Sheet 1: Semua Data Uji
    df_all.to_excel(writer, sheet_name="Semua Data Uji", index=False)
    
    # Sheet per Kategori
    pd.DataFrame({"Text Aduan": binkon_test}).to_excel(writer, sheet_name="Bina Konstruksi", index=False)
    pd.DataFrame({"Text Aduan": sda_test}).to_excel(writer, sheet_name="Sumber Daya Air", index=False)
    pd.DataFrame({"Text Aduan": tataruang_test}).to_excel(writer, sheet_name="Tata Ruang", index=False)
    pd.DataFrame({"Text Aduan": jalan_test}).to_excel(writer, sheet_name="Bidang Jalan", index=False)
    pd.DataFrame({"Text Aduan": bukanpupr_test}).to_excel(writer, sheet_name="Bukan PUPR", index=False)

df_all.to_csv(csv_path, index=False)
print(f"File Data Uji berhasil dibuat!\n1. Excel: {excel_path} (Terdiri dari sheet Semua Data Uji & sheet per bidang)\n2. CSV  : {csv_path}")
