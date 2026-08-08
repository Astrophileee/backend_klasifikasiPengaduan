import pandas as pd
import numpy as np

# Data Tambahan untuk Menyeimbangkan Dataset Klasifikasi Pengaduan PUPR

binkon_data = [
    # Struktur & Jembatan (Binkon)
    "Struktur jembatan di Ciranjang sudah goyang dan retak pada gelagar beton saat dilalui kendaraan berat.",
    "Kondisi struktur tiang penyangga jembatan mengalami keretakan parah dan butuh audit kelaikan konstruksi.",
    "Mohon tim bina konstruksi melakukan pengujian kekuatan struktur beton dan fondasi gedung fasilitas publik.",
    "Penyangga rangka baja jembatan di wilayah Cibeber terlihat miring dan sambungan bautnya kendur, perlu inspeksi teknis.",
    "Struktur pondasi jembatan penyeberangan mengalami penurunan tanah yang signifikan, mohon audit keandalan struktur.",
    "Kualitas campuran semen dan besi tulangan pada proyek fisik bangunan tidak sesuai spesifikasi teknis konstruksi.",
    "Dinding struktur gedung pemerintah mengalami keretakan struktural yang membahayakan keselamatan pengguna.",
    "Mohon pengawasan ketat terhadap sertifikasi tenaga kerja teknis dan pengujian sampel material beton proyek gedung.",
    "Audit kelaikan fungsi struktur bangunan dan jembatan tua di daerah Pacet perlu segera dilakukan oleh tim Binkon.",
    "Retakan pada struktur penopang jembatan utama membesar setelah gempa, butuh analisis keandalan bangunan teknis.",
    "Pengawasan mutu konstruksi beton pada jembatan penghubung desa terkesan asal-asalan dan tidak memenuhi standar ISO.",
    "Pondasi penahan struktur jembatan ambles sebagian, mohon tim teknis bina konstruksi turun mengecek ketahanan bangunan.",
    "Konstruksi atap gedung fasilitas masyarakat retak pada balok penopang utama, butuh audit keselamatan fisik.",
    "Kontraktor pelaksana proyek gedung diduga tidak menerapkan K3 konstruksi dan standar teknis struktur bangunan.",
    "Mohon dilakukan sertifikasi kelaikan bangunan dan audit mutu material pada konstruksi penahan tanah.",
    "Pengujian teknis laboratorium untuk kuat tekan beton pada proyek jembatan kabupaten harus diperketat.",
    "Kerusakan struktural pada jembatan bentang panjang membutuhkan evaluasi teknis tim ahli bina konstruksi.",
    "Dinding tiang beton penyangga jembatan retak bergelombang, khawatir struktur utama patah atau roboh.",
    "Pemeriksaan kelaikan fungsi struktur fisik bangunan puskesmas yang baru selesai dibangun oleh dinas teknis.",
    "Retak rambut pada kolom dan balok struktur jembatan perlu diinjeksi epoxy dan diaudit ketahanannya.",
    "Struktur jembatan gantung mengalami pergeseran kawat seling baja dan dudukan pondasi retak.",
    "Audit mutu beton dan pengawasan teknis pekerjaan konstruksi sipil gedung olahraga kabupaten.",
    "Pekerjaan bekisting dan pembesian jembatan tidak sesuai gambar rencana teknis dari dinas bina konstruksi.",
    "Penyelidikan tanah dan uji daya dukung pondasi untuk konstruksi jembatan baru belum memadai.",
    "Mohon peninjauan ulang terhadap hasil uji kelayakan struktur fisik jembatan di jalur utama kabupaten.",
    "Keretakan pada gelagar komposit jembatan butuh inspeksi khusus dari Seksi Pembinaan Konstruksi.",
    "Pengawasan keselamatan kerja dan kelaikan alat berat pada lokasi proyek konstruksi jembatan.",
    "Struktur plat lantai jembatan bergetar sangat kuat saat truk lewat, butuh perkuatan struktur teknis.",
    "Bangunan penahan tebing konstruksi jalan retak di bagian fondasi bawah, minta audit kelayakan fisik.",
    "Kualitas pekerjaan konstruksi beton cor jembatan dinilai rendah dan bermutu jelek oleh masyarakat.",
    "Struktur jembatan penyangga beton ambles beberapa sentimeter, butuh rekomendasi teknis bina konstruksi.",
    "Inspeksi rutinitas kelaikan bangunan jembatan lama untuk memastikan keamanan struktur fisik.",
    "Sertifikasi keahlian teknis kontraktor dan pengawasan standar mutu material pada konstruksi sipil.",
    "Evaluasi kegagalan struktur penahan tanah di lokasi proyek konstruksi fasilitas umum.",
    "Kerusakan pada struktur tiang pancang jembatan membutuhkan perbaikan teknis berstandar konstruksi.",
    "Jembatan beton mengalami defleksi lenturan berlebih pada rangka tengahnya, butuh audit teknis.",
    "Tim ahli bina konstruksi mohon mengecek integritas struktur jembatan penghubung antar kecamatan.",
    "Hasil uji tes beton cor proyek fisik dinas diduga tidak memenuhi syarat karakteristik teknis minimum.",
    "Penanganan perkuatan struktur jembatan tua dengan metode koping dan penambahan gelagar baja.",
    "Kelayakan teknis fondasi cakar ayam pada pembangunan gedung serbaguna harus diperiksa UPTD Binkon."
]

sda_data = [
    # Sumber Daya Air (SDA)
    "Debit air irigasi ke persawahan warga tersumbat akibat pendangkalan bendung sekunder di Sukanagara.",
    "Pintu air bendungan macet tidak bisa dibuka sehingga pembagian air ke saluran pertanian tidak merata.",
    "Tanggul penahan luapan sungai jebol dihantam banjir, mohon perbaikan dinding saluran sungai segera.",
    "Pencemaran zat limbah di aliran sungai irigasi membuat pasokan air bersih untuk tani terganggu.",
    "Saluran irigasi primer mengalami keretakan dinding dan kebocoran debit air di mana-mana.",
    "Pendangkalan lumpur di bendungan membuat daya tampung air berkurang dan memicu banjir saat hujan.",
    "Tanggul sungai di daerah Cikalongkulon kritis dan rawan jebol saat debit air sungai naik.",
    "Pengerukan sedimentasi lumpur di saluran irigasi induk belum dilaksanakan sehingga air mampet.",
    "Pintu pengatur debit air irigasi rusak diterjang arus sungai, mohon penggantian unit pintu air.",
    "Normalisasi sungai dan pembuatan tembok penahan tanah di bantaran sungai rawan luapan air.",
    "Pompa air irigasi pertanian bantuan dinas mati total, persawahan warga terancam kekeringan.",
    "Kerusakan pada bangunan bagi irigasi menyebabkan pasokan air ke petak sawah hilir terhenti.",
    "Tanggul darurat dari bronjong penahan aliran sungai roboh tergerus arus deras hujan malam.",
    "Pencemaran sampah di pintu air utama menyebabkan penyumbatan parah aliran debit sungai.",
    "Bangunan cekdam penahan lahar dan sedimentasi di hulu sungai rusak tertutup material batu.",
    "Pelimpah bendungan (spillway) retak dan terancam tergerus saat luapan banjir musim hujan.",
    "Permohonan pengerukan alur sungai yang mengalami penyempitan di wilayah dekat pemukiman.",
    "Kerusakan pada plengsengan saluran irigasi sekunder di Desa Sukamaju memicu kebocoran air.",
    "Pembagian alokasi air irigasi antar desa tidak adil karena pintu air dikunci secara liar.",
    "Sungai Citarum daerah tangkapan air butuh pengerukan sedimentasi lumpur dan sampah plastik.",
    "Tanggul irigasi bocor meluap ke jalan desa dan merusak pekarangan rumah warga sekitar.",
    "Krisis pasokan air bersih irigasi akibat rusaknya intake bendungan di daerah pesisir.",
    "Pemasangan batu bronjong penahan erosi di belokan arus sungai yang mengikis tanah warga.",
    "Saluran pembuang air banjir tersumbat eceng gondok dan lumpur tebal di kecamatan Warungkondang.",
    "Kondisi embung penampung air hujan mengalami kebocoran pada lapisan dinding geomembran.",
    "Luapan air sungai melimpah ke areal perkebunan karena tanggul penahan sungai terlalu rendah.",
    "Perbaikan pintu air irigasi tersier yang patah pada engkol pemutar roda gigi pengatur.",
    "Pembangunan turap beton penahan tebing sungai untuk mencegah longsoran bantaran sungai.",
    "Sungai mengalami penyempitan debit akibat penumpukan material sisa banjir bandang.",
    "Sumur resapan dan bangunan penampung air hujan untuk konservasi sumber daya air daerah hulu.",
    "Pembersihan kotoran kayu dan sampah liar yang menyumbat di bawah jembatan saluran air sungai.",
    "Rehabilitasi jaringan irigasi desa yang sudah tua agar aliran air sampai ke ujung sawah.",
    "Dinding penahan debit air di dam selokan primer pecah dan merembes ke pemukiman penduduk.",
    "Pemasangan pintu air otomatis pada sudetan sungai guna menanggulangi genangan banjir.",
    "Inspeksi berkala pada keandalan struktur bendungan dan sarana prasarana air di Cianjur.",
    "Air irigasi meluap karena drainase induk sungai tidak mampu menampung curah hujan tinggi.",
    "Pekerjaan pengerukan embung desa untuk cadangan pasokan air pertanian musim kemarau.",
    "Pembuatan kirmir dan pasangan batu kali pada saluran air pembuangan di tepi pemukiman.",
    "Kondisi saluran pengeluar bendungan tersumbat bongkahan batu besar dari hulu sungai.",
    "Penataan ulang alur alir sungai guna mengembalikan fungsi alami kawasan penampungan air."
]

tata_ruang_data = [
    # Tata Ruang
    "Penataan ruang terbuka hijau RTH di pusat kota Cianjur minim fasilitas publik dan terkesan semrawut.",
    "Alih fungsi lahan pertanian pangan berkelanjutan menjadi kawasan industri tanpa izin tata ruang.",
    "Pelanggaran garis sempadan bangunan GSB di sepanjang jalan protokol yang memicu penyempitan trotoar.",
    "Pembangunan gedung komersial tidak memiliki izin prinsip pemanfaatan ruang dan PBG bangunan.",
    "Pengawasan zonasi kawasan permukiman yang tidak sesuai dengan Rencana Detail Tata Ruang RDTR.",
    "Pemanfaatan lahan resapan air untuk perumahan swasta melanggar tata ruang wilayah kabupaten.",
    "Pembangunan ruko menutupi akses jalan umum dan menyertolak batas sempadan sungai kota.",
    "Lahan hijau lindung dikepras secara liar untuk kavling pemukiman tanpa rekom teknis tata ruang.",
    "Penertiban bangunan liar di sepanjang sempadan trotoar dan kawasan jalur hijau perkotaan.",
    "Bangunan pabrik berdiri di kawasan lindung resapan air yang melanggar Perda Tata Ruang.",
    "Evaluasi kesesuaian kegiatan pemanfaatan ruang KKPR untuk izin usaha kafeteria di RTH.",
    "Permohonan peta Rencana Tata Ruang Wilayah RTRW Cianjur untuk kepastian informasi zonasi.",
    "Papan reklame dan baliho raksasa berdiri di zona terlarang kawasan cagar budaya dan RTH.",
    "Pembangunan gedung minimarket melanggar batas jarak minimum sempadan jalan dan trotoar.",
    "Penyalahgunaan izin lokasi usaha yang tidak sesuai dengan peruntukan rencana tata ruang.",
    "Banyak bangunan permanen didirikan di atas lahan fasos fasum yang seharusnya untuk taman.",
    "Pelanggaran Koefisien Dasar Bangunan KDB yang melebihi ambang batas intensitas pemanfaatan ruang.",
    "Pengecekan batas peta tata ruang atas sengketa pemanfaatan lahan industri di pemukiman.",
    "Penataan kawasan alun-alun kota dan koridor jalan agar sesuai dengan estetika tata ruang.",
    "Alih fungsi jalur hijau di bawah tebing menjadi deretan lapak pedagang tanpa tata kelola.",
    "Audit tata ruang terhadap pendirian bangunan di kawasan rawan bencana gempa dan longsor.",
    "Pembangunan pagar tembok tinggi yang menutup akses lorong fasilitas umum antar kampung.",
    "Pemasangan batas patok zonasi kawasan pertanian pangan berkelanjutan LP2B di desa.",
    "Pelanggaran penetapan fungsi ruang kawasan hutan tutupan menjadi areal perkebunan pribadi.",
    "Izin tata ruang pengembang perumahan tidak menyediakan lahan pemakaman dan taman bermain.",
    "Pengawasan rekomendasi kesesuaian tata ruang untuk syarat penerbitan persetujuan bangunan.",
    "Penyertolan sempadan irigasi oleh bangunan gudang swasta yang melanggar aturan zonasi.",
    "Penyusunan dokumen analisis mengenai dampak lalu lintas dan penataan ruang estetika kota.",
    "Penyegelan bangunan komersial yang berdiri tanpa Dokumen Informasi Kesesuaian Tata Ruang.",
    "Lahan konservasi air tanah beralih fungsi menjadi area tambang galian C tanpa izin ruang.",
    "Penataan pedestrian dan taman jalan agar teratur dan indah sesuai masterplan kota.",
    "Bangunan menara telekomunikasi BTS didirikan dekat rumah tanpa izin peruntukan tata ruang.",
    "Pengaduan alih fungsi taman kota menjadi tempat parkir liar dan tempat jualan PKL.",
    "Monitoring lapangan terhadap dugaan manipulasi izin zonasi bangunan gedung bertingkat.",
    "Pemanfaatan ruang kawasan pesisir pantai yang tidak mengindahkan peta zonasi wilayah.",
    "Penertiban pelanggaran peruntukan lahan pada kawasan sempadan danau dan waduk air.",
    "Surat peringatan pelanggaran tata ruang terhadap pemutihan izin bangunan tidak berizin.",
    "Penataan ruang kawasan wisata perkotaan agar selaras dengan aspek lingkungan hidup.",
    "Sengketa batas ruang antara kawasan industri manufaktur dengan zona pemukiman warga.",
    "Pengawasan berkala implementasi Perda RTRW di tingkat kecamatan dan desa se-Kabupaten."
]

bukan_pupr_data = [
    # Bukan PUPR
    "Lampu penerangan jalan umum PJU di sepanjang jalan Cipanas mati total saat malam hari.",
    "Penumpukan sampah liar di pinggir jalan menimbulkan bau busuk dan lalat di pemukiman.",
    "Antrean pembuatan e-KTP dan Kartu Keluarga di kantor Dinas Dukcapil sangat lama dan membludak.",
    "Pencairan bantuan sosial bansos PKH belum diterima warga miskin di Desa Sukaratu.",
    "Tarif angkutan umum angkot naik secara sepihak dan tidak sesuai standar SK Bupati.",
    "Gangguan kebisingan dari suara musik knalpot brong kendaraan malam hari sangat mengganggu.",
    "Penertiban pedagang kaki lima PKL yang berjualan di atas badan jalan oleh Satpol PP.",
    "Pungutan liar pungli parkir oleh oknum tidak dikenal di kawasan pasar tradisional.",
    "Pelayanan medis di Puskesmas terkesan lambat dan petugas kurang ramah pada pasien.",
    "Bantuan pupuk bersubsidi untuk kelompok tani tidak kunjung didistribusikan secara merata.",
    "Lampu lalu lintas traffic light di perempatan jalan padam sehingga bikin macet parah.",
    "Pengaduan kasus pencurian dan gangguan keamanan lingkungan di pemukiman warga.",
    "Penyaluran beras bantuan pangan pemerintah daerah terlambat sampai ke desa terpencil.",
    "Syarat pengurusan surat izin usaha mikro kecil NIB di dinas perizinan terlalu rumit.",
    "Banyak anak putus sekolah di wilayah pelosok butuh program beasiswa pendidikan dinas.",
    "Pencemaran suara kebisingan pabrik tekstil di malam hari mengganggu jam tidur warga.",
    "Permohonan perbaikan fasilitas sarana olahraga lapangan sepak bola desa ke Dispora.",
    "Penanganan hewan liar anjing gila dan ular masuk ke rumah penduduk oleh damkar.",
    "Penagihan pinjaman online ilegal yang melakukan teror ancaman ke kontak warga.",
    "Pencetakan fisik kartu identitas anak KIA tidak tersedia stok blangko di kecamatan.",
    "Pengalihan rute angkutan kota yang memicu gesekan antar sopir trayek angkot.",
    "Keluhan lambatnya respon damkar saat terjadi kebakaran rumah di kampung cisarua.",
    "Pungutan biaya administrasi pendaftaran sekolah negeri yang melebihi ketentuan.",
    "Jadwal pengangkutan sampah mingguan oleh dinas kebersihan sering terlambat 3 hari.",
    "Permohonan lampu penerangan PJU untuk jalan gang lingkungan pemukiman yang gelap.",
    "Penertiban aksi balap liar remaja motor di jalan raya jalur luar kota saat tengah malam.",
    "Bantuan modal usaha bagi pelaku UMKM ekonomi kreatif belum cair dari dinas terkait.",
    "Dugaan manipulasi kelulusan penerimaan peserta didik baru PPDB di SMA negeri.",
    "Pencemaran udara dari asap pembakaran sampah pembakaran ban liar dekat sekolah.",
    "Pengatasan wabah penyakit demam berdarah DBD dengan penyemprotan fogging dari dinkes.",
    "Permohonan perbaikan alat penerangan PJU bertenaga surya solar cell yang rusak.",
    "Antrean pendaftaran nomor BPJS Kesehatan di kantor cabang mengalami eror sistem.",
    "Pembersihan spanduk dan iklan liang yang ditempel di tiang listrik jalan raya.",
    "Pelatihan kerja otomotif dan las listrik gratis di balai latihan kerja BLK kabupaten.",
    "Pengaduan terkait pelayanan pendaftaran tanah sistematis lengkap PTSL sertifikat.",
    "Penanganan kasus kekerasan anak dan wanita di bawah umur oleh dinas perlindungan.",
    "Penyemprotan disinfektan untuk pencegahan penularan penyakit ternak oleh dinas peternakan.",
    "Penertiban tempat hiburan malam yang beroperasi melebihi jam operasional Perda.",
    "Informasi jadwal pelayanan mobil keliling perpanjangan SIM dan STNK kepolisian.",
    "Penyuluhan kesehatan tentang gizi buruk stunting untuk ibu hamil di posyandu."
]

# Kombinasikan semua data balancing
data_list = []

for text in binkon_data:
    data_list.append({"Text Aduan": text, "Kategori": "Bidang Bina Konstruksi dan Teknik"})

for text in sda_data:
    data_list.append({"Text Aduan": text, "Kategori": "Bidang Sumber Daya Air"})

for text in tata_ruang_data:
    data_list.append({"Text Aduan": text, "Kategori": "Bidang Tata Ruang"})

for text in bukan_pupr_data:
    data_list.append({"Text Aduan": text, "Kategori": "Bukan PUTR"})

df_balance = pd.DataFrame(data_list)

# Simpan ke file excel baru
file_path = "Dataset_Tambahan_Balancing.xlsx"
df_balance.to_excel(file_path, index=False)
print(f"Dataset Tambahan Balancing berhasil dibuat! Total {len(df_balance)} baris ditambahkan ke '{file_path}'.")
