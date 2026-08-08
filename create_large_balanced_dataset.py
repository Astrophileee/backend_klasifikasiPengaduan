import pandas as pd
import random

# Script untuk membuat Dataset Tambahan Besar & Bervariasi (~200 data per kategori non-jalan)

locations = [
    "Cianjur", "Ciranjang", "Cibeber", "Cilaku", "Cikalongkulon", "Sukanagara", "Takokak", "Cikadu",
    "Paceti", "Cipanas", "Sukaresmi", "Warungkondang", "Gekbrong", "Cibeber", "Kadupandak", "Cijati",
    "Tanggeung", "Agrabinta", "Sindangbarang", "Cidaun", "Leles", "Campaka", "Karangtengah", "Mande"
]

binkon_templates = [
    "Struktur {obj} di {loc} retak parah dan bergetar saat dilewati, butuh audit kelaikan konstruksi segera.",
    "Mohon tim bina konstruksi memeriksa ketahanan struktur {obj} di {loc} yang mengalami keretakan pada kolom beton.",
    "Kondisi {obj} di daerah {loc} miring dan fondasinya ambles, membahayakan keselamatan warga.",
    "Kualitas material semen dan pembesian proyek {obj} di {loc} diduga tidak memenuhi standar teknis mutu.",
    "Pengawasan K3 dan kelaikan alat pada pekerjaan konstruksi {obj} di {loc} terkesan diabaikan kontraktor.",
    "Hasil uji lab kuat tekan beton proyek {obj} di {loc} tidak sesuai spesifikasi teknis dinas.",
    "Dinding penahan tanah pada {obj} di {loc} retak bergelombang, butuh evaluasi keandalan struktur.",
    "Penyangga rangka baja {obj} di {loc} mengalami korosi parah dan baut sambungannya banyak yang lepas.",
    "Audit fisik kelaikan bangunan {obj} di {loc} pasca gempa bumi harus segera dilaksanakan.",
    "Sertifikasi tenaga ahli konstruksi dan pengujian sampel material proyek {obj} di {loc} mohon diperketat.",
    "Perkuatan struktur {obj} tua di {loc} membutuhkan rekomendasi teknis resmi dari seksi binkon.",
    "Pelaksana proyek {obj} di {loc} diduga melanggar gambar rencana teknis dan gambar detail struktur.",
    "Pekerjaan cor beton {obj} di {loc} tampak keropos dan mutunya sangat jelek.",
    "Uji beban dan inspeksi keselamatan struktur {obj} di {loc} belum pernah dilakukan sejak selesai dibangun.",
    "Kerusakan pada struktur tiang pancang {obj} di {loc} berpotensi menyebabkan kegagalan bangunan.",
    "Tiang gelagar komposit pada {obj} di {loc} terlihat mengarah melengkung ke bawah melebihi batas toleransi.",
    "Pondasi cakar ayam {obj} di {loc} tergerus air dan tanah penopangnya longsor sebagian.",
    "Bina konstruksi mohon mengecek mutu beton dan kelaikan fungsi fisik bangunan {obj} di {loc}.",
    "Pekerjaan balok dan kolom penyangga pada {obj} di {loc} tidak dipasang tulangan sengkram yang memadai.",
    "Laporan keretakan struktural pada balok penopang atap {obj} di {loc} butuh penanganan ahli teknik."
]

binkon_objects = [
    "jembatan utama", "jembatan gantung", "jembatan penghubung desa", "gedung puskesmas", "gedung sekolah",
    "gedung olahraga OHR", "bangunan pasar desa", "dinding penahan tebing", "jembatan penyeberangan",
    "gedung serbaguna", "fasilitas kesehatan", "gedung kantor kecamatan", "penyangga jembatan",
    "fondasi jembatan beton", "gelagar jembatan baja", "tiang penyangga struktur", "bangunan pos pengawas"
]

sda_templates = [
    "Debit air irigasi ke persawahan di {loc} mampet total akibat pendangkalan saluran di {obj}.",
    "Tanggul {obj} di {loc} jebol dihantam banjir, air meluap merendam pemukiman dan sawah warga.",
    "Pintu air pada {obj} di {loc} macet dan kuncinya rusak, pembagian air pertanian jadi tidak merata.",
    "Normalisasi pendangkalan lumpur dan pengerukan sedimentasi pada {obj} di {loc} sangat mendesak.",
    "Dinding penahan sungai kirmir pada {obj} di {loc} ambrol tergerus derasnya aliran air hujan.",
    "Saluran irigasi primer {obj} di {loc} retak dan mengalami bocor debit air di sepanjang alur.",
    "Cekdam penahan lahar dan kotoran lumpur di {loc} tertutup batu besar, butuh pengerukan alat berat.",
    "Pencemaran limbah cair di aliran {obj} di {loc} merusak kualitas air bersih untuk pertanian.",
    "Pemasangan bronjong batu penahan erosi tebing pada {obj} di {loc} untuk mencegah tanah longsor.",
    "Pelimpah bendungan spillway pada {obj} di {loc} retak dan berisiko luap saat musim hujan.",
    "Pompa air irigasi bantuan dinas di {loc} mati total, ratusan hektar sawah terancam gagal panen.",
    "Bangunan bagi alokasi air pada {obj} di {loc} patah sehingga air mampet di bagian hilir.",
    "Pembersihan eceng gondok dan sampah kayu yang menyumbat alur {obj} di {loc}.",
    "Kondisi embung penampung air hujan di {loc} mengalami kebocoran dinding retak pasangan batu.",
    "Pembangunan turap penahan banjir di sepanjang bantaran {obj} di {loc} mohon dilanjutkan.",
    "Sudetan air dan pengerukan saluran pembuang di {loc} guna menanggulangi banjir tahunan.",
    "Rehabilitasi jaringan irigasi desa pada {obj} di {loc} agar air mengalir sampai ujung petak sawah.",
    "Pintu pengatur debit air irigasi tersier di {loc} dicuri oknum, mohon penggantian unit baru.",
    "Aliran air {obj} di {loc} meluap ke permukiman warga karena dimensi selokan terlalu kecil.",
    "Inspeksi rutin kondisi fisik dan keandalan struktur bendung {obj} di {loc} sebelum musim hujan."
]

sda_objects = [
    "sungai utama", "saluran irigasi sekunder", "bendung sungai", "pintu air irigasi", "tanggul penahan banjir",
    "embung penampung air", "cekdam sedimentasi", "saluran pembuang induk", "kirmir bantaran sungai",
    "intake air irigasi", "bangunan bagi air", "drainase primer", "turap pasangan batu kali"
]

tataruang_templates = [
    "Pembangunan {obj} di {loc} diduga tidak memiliki izin pemanfaatan ruang KKPR dan PBG.",
    "Alih fungsi lahan {obj} di {loc} menjadi kawasan komersial melanggar Perda Tata Ruang RTRW.",
    "Pelanggaran garis sempadan bangunan GSB pada proyek {obj} di {loc} memakan area trotoar jalan.",
    "Pengawasan zonasi kawasan permukiman di {loc} semrawut akibat maraknya pendirian {obj} liar.",
    "Pemanfaatan kawasan lindung dan resapan air di {loc} untuk lokasi {obj} harus ditertibkan.",
    "Pembangunan {obj} di {loc} melanggar koefisien dasar bangunan KDB dan menutup resapan tanah.",
    "Papan reklame baliho di {loc} berdiri di kawasan RTH taman kota tanpa izin peruntukan ruang.",
    "Penertiban lapak pedagang di atas sempadan sungai dan jalur hijau di wilayah {loc}.",
    "Pengembangan areal perumahan {obj} di {loc} tidak menyediakan lahan RTH dan pemakaman umum.",
    "Penyalahgunaan rekomendasi tata ruang untuk mendirikan pabrik industri di dekat {obj} permukiman.",
    "Pengecekan peta batas zonasi tata ruang terkait sengketa pemanfaatan lahan di {loc}.",
    "Audit penataan ruang terhadap bangunan {obj} di kawasan rawan bencana bahaya longsor {loc}.",
    "Bangunan tembok pagar tinggi menutup akses lorong fasilitas publik warga di {loc}.",
    "Pemasangan patok batas kawasan pertanian pangan berkelanjutan LP2B di wilayah {loc}.",
    "Menara BTS telekomunikasi didirikan tanpa izin peruntukan ruang dan persetujuan warga {loc}.",
    "Penataan koridor jalan dan estetika kota di {loc} agar sesuai dengan masterplan tata ruang.",
    "Bangunan permanen {obj} berdiri di atas tanah fasos fasum pemerintah di daerah {loc}.",
    "Alih fungsi taman kota RTH di {loc} menjadi lokasi parkir kendaraan dan lapak PKL liar.",
    "Surat peringatan penyegelan terhadap bangunan {obj} di {loc} yang melanggar aturan zonasi.",
    "Pemeriksaan kesesuaian tata ruang kawasan pesisir dan sempadan danau di wilayah {loc}.",
    "Pengosongan lahan dan penertiban rumah warga di bantaran kali {loc} sesuai rencana tata kota.",
    "Pembebasan lahan dinas di bantaran daerah aliran sungai {loc} untuk program rencana tata ruang.",
    "Penataan dan pengosongan bangunan di bantaran sungai {loc} yang menempati lahan pemerintah.",
    "Tuntutan keadilan dan uang kerohiman atas pembebasan lahan rumah di bantaran kali {loc} untuk tata kota.",
    "Pengosongan rumah warga yang menempati lahan dinas PU di bantaran kali sesuai rencana tata kota {loc}."
]

tataruang_objects = [
    "gedung ruko", "pabrik industri", "perumahan swasta", "minimarket", "bangunan komersial",
    "lapak jualan liar", "gudang material", "taman RTH", "zona sempadan sungai", "jalur hijau kota"
]

bukanpupr_templates = [
    "Lampu penerangan jalan umum PJU di wilayah {loc} mati total, jalanan gelap dan rawan kejahatan.",
    "Penumpukan sampah liar di tepi jalan kawasan {loc} menimbulkan bau busuk dan lalat.",
    "Pelayanan pengurusan e-KTP, KK, dan Akta di kantor Dukcapil {loc} sangat lambat dan antre.",
    "Pencairan bantuan sosial PKH dan BLT untuk warga kurang mampu di {loc} tidak kunjung turun.",
    "Tarif angkutan umum angkot di {loc} naik sepihak melebihi aturan standar resmi dinas perhubungan.",
    "Penertiban pedagang kaki lima PKL yang berjualan di bahu jalan oleh petugas Satpol PP {loc}.",
    "Maraknya aksi balap liar kendaraan motor di jalan raya {loc} sangat mengganggu ketertiban umum.",
    "Lampu lalu lintas traffic light di perempatan jalan {loc} mati sehingga bikin kemacetan parah.",
    "Pelayanan medis dan stok obat di Puskesmas {loc} terkesan lambat dan petugas kurang ramah.",
    "Distribusi pupuk bersubsidi untuk kelompok tani di desa {loc} tersendat dan tidak merata.",
    "Pungutan liar pungli parkir oleh oknum jukir liar di area pasar {loc} sangat meresahkan warga.",
    "Penanganan sarang tawon dan sarang ular di pemukiman warga {loc} oleh tim petugas Damkar.",
    "Syarat pengurusan pendaftaran izin usaha mikro NIB di dinas perizinan {loc} terlalu berbelit.",
    "Pencemaran asap pembakaran sampah dan asap pabrik di sekitar lingkungan pemukiman {loc}.",
    "Jadwal pengangkutan truk sampah ke TPA di kawasan {loc} sering terlambat hingga seminggu.",
    "Penyuluhan pencegahan stunting dan pelayanan posyandu balita di desa {loc} butuh perhatian.",
    "Pengaduan aksi kejahatan curanmor dan pos ronda keamanan lingkungan pemukiman {loc}.",
    "Pelatihan kerja montir dan las gratis di balai latihan kerja BLK kabupaten untuk pemuda {loc}.",
    "Sertifikasi tanah PTSL gratis dari pertanahan untuk warga miskin di {loc} belum selesai.",
    "Pencegahan wabah penyakit demam berdarah DBD melalui kegiatan fogging dari dinkes {loc}."
]

# Generate Synthetic Balanced Rows (~200 per category)
random.seed(42)
new_rows = []

def generate_samples(templates, objects, label_name, count=200):
    samples = []
    for _ in range(count):
        tmpl = random.choice(templates)
        loc = random.choice(locations)
        if "{obj}" in tmpl:
            obj = random.choice(objects)
            text = tmpl.format(loc=loc, obj=obj)
        else:
            text = tmpl.format(loc=loc)
        samples.append({"Text Aduan": text, "Kategori": label_name})
    return samples

new_rows.extend(generate_samples(binkon_templates, binkon_objects, "Bidang Bina Konstruksi dan Teknik", 200))
new_rows.extend(generate_samples(sda_templates, sda_objects, "Bidang Sumber Daya Air", 200))
new_rows.extend(generate_samples(tataruang_templates, tataruang_objects, "Bidang Tata Ruang", 200))
new_rows.extend(generate_samples(bukanpupr_templates, [], "Bukan PUTR", 210))

df_large_balance = pd.DataFrame(new_rows)
file_path = "Dataset_Tambahan_Balancing.xlsx"
df_large_balance.to_excel(file_path, index=False)
print(f"Berhasil membuat {len(df_large_balance)} data tambahan bervariasi di '{file_path}'!")
