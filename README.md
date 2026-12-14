# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Lembaga Pendidikan Tinggi / Edutech menghadapi tantangan besar terkait tingginya tingkat *student attrition* (mahasiswa yang tidak menyelesaikan studinya/keluar sebelum lulus). Fenomena *dropout* ini tidak hanya berdampak negatif pada reputasi akademis institusi, tetapi juga secara langsung mengurangi pendapatan jangka panjang perusahaan. Oleh karena itu, diperlukan pendekatan berbasis data (*data-driven*) untuk memprediksi potensi *dropout* secara lebih awal agar langkah preventif dan intervensi yang tepat dapat segera dilakukan.

### Permasalahan Bisnis

1. **Tingginya Angka Dropout Mahasiswa:** Terdapat proporsi signifikan mahasiswa yang berhenti di tengah jalan (sekitar 32,1% dari total populasi mahasiswa pada himpunan data).
2. **Identifikasi Dini Faktor Risiko:** Kurangnya visibilitas institusi terhadap faktor-faktor utama yang paling memicu *dropout* (seperti kinerja akademis di semester awal, status akademik/keuangan, beban unit kurikuler, hingga demografi).
3. **Optimasi Alokasi Bantuan & Intervensi:** Belum adanya sistem penunjang keputusan untuk memprioritaskan mahasiswa yang membutuhkan bantuan bimbingan akademis maupun keringanan finansial/beasiswa secara presisi.

### Cakupan Proyek

1. **Data Cleaning & Preprocessing:** 
   - Konversi variabel target `Status` (Dropout vs. Non-Dropout) menjadi target biner (`Target`: 1 untuk Dropout, 0 untuk Non-Dropout).
   - Penyesuaian tipe data kategorikal dan kontinu untuk 36 fitur pendukung.
   - Pengecekan *missing values* dan data duplikat.
2. **Exploratory Data Analysis (EDA):**
   - Analisis distribusi demografi (seperti *Age at Enrollment* dan jenis kelamin).
   - Analisis performa akademis per semester (*Curricular Units Approved, Grade, Enrollment*).
   - Analisis faktor ekonomi/sosial (status pembayaran SPP/`Tuition fees up to date`, pemegang beasiswa/`Scholarship holder`, penunggak utang/`Debtor`).
3. **Business Dashboard Development:**
   - Menyusun dasbor interaktif berbasis Business Intelligence untuk memberikan pemantauan real-time terhadap statistik akademis, demografi, dan profil risiko mahasiswa.
4. **Conclusion & Recommendation:**
   - Menarik kesimpulan berdasarkan pola data dan merumuskan strategi atau aksi nyata (*Action Items*) bagi manajemen institusi.

### Persiapan

- **Sumber Data:** Dataset siswa/mahasiswa Edutech [data.csv](<https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv>) yang terdiri dari 4.424 baris data dan 37 kolom (meliputi data demografi, kualifikasi terdahulu, indikator ekonomi makro, performa unit kurikuler semester 1 & 2, serta status akhir mahasiswa).

- **Setup Environment:**
```bash
# Membuat virtual environment (opsional)
python -m venv venv
source venv/bin/activate  # Untuk Linux/Mac
# venv\Scripts\activate   # Untuk Windows

# Instalasi library yang dibutuhkan
pip install pandas numpy matplotlib seaborn scikit-learn
```

## Menjalankan Prototype Streamlit

1. Pastikan semua file berikut berada dalam satu folder:
   - `app.py`
   - `model-1.joblib`
   - `data.csv`
   - `requirements.txt`
2. Buat dan aktifkan virtual environment, lalu instal dependency:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Jalankan aplikasi dari folder proyek:

```bash
streamlit run app.py
```

4. Buka alamat lokal yang ditampilkan Streamlit, biasanya `http://localhost:8501`.

## Deployment Streamlit Community Cloud

1. Unggah proyek ke repository GitHub yang berisi `app.py`, `model-1.joblib`, `data.csv`, dan `requirements.txt`.
2. Buka [Streamlit Community Cloud](https://share.streamlit.io/) dan masuk dengan akun GitHub.
3. Pilih **Deploy an app**, lalu isi:
   - Repository: repository GitHub proyek ini
   - Branch: branch utama, misalnya `main`
   - Main file path: `app.py`
4. Tekan **Deploy**. Streamlit akan menginstal dependency dari `requirements.txt` dan menjalankan `app.py`.

Karena file model dan dataset dibaca menggunakan path relatif terhadap `app.py`, aplikasi dapat dijalankan baik secara lokal maupun pada Streamlit Community Cloud tanpa perubahan path.

## Link Streamlit
https://devi-lam-projek-akhir-penerepan-ds-app-d5k3mh.streamlit.app/

## Business Dashboard

Business Dashboard ini dirancang untuk membantu pemangku kepentingan (stakeholders) dalam mengawasi performa mahasiswa dan mengidentifikasi potensi dropout sejak dini secara intuitif.

Komponen Utama Dashboard:
Overview Key Metrics (KPIs):

- Total Mahasiswa Terdaftar (4.424 siswa)

- Angka Putus Sekolah / Dropout Rate (~32.1%)

- Tingkat Kelulusan / Graduation Rate

- Academic Performance Tracking:

    - Distribusi unit kurikuler yang disetujui (Approved Units) pada Semester 1 dan Semester 2.
    - Korelasi antara rata-rata nilai semester (Semester Grade) dengan status kelulusan.

- Financial & Demographic Segmentation:

    - Status Ketepatan Pembayaran SPP (Tuition_fees_up_to_date) vs. Dropout Rate.
    - Proporsi Pemegang Beasiswa (Scholarship_holder) dan Penunggak Biaya (Debtor).
    - Distribusi Usia Pendaftaran (Age at Enrollment) dan Jenis Program Studi (Course).

Link Dashboard: https://datastudio.google.com/reporting/c3c4899b-3611-477c-8c86-20bfdcadd431



## Conclusion

Berdasarkan hasil analisis data eksploratif (EDA) pada dataset Edutech, dapat disimpulkan beberapa hal utama:

1. Faktor Akademis Semester Awal adalah Prediktor Utama: Mahasiswa yang gagal menyelesaikan/menyetujui unit mata kuliah (Curricular units approved) pada semester 1 dan semester 2 memiliki kecenderungan dropout yang jauh lebih tinggi. Rata-rata nilai (grade) semester awal yang rendah berbanding lurus dengan peningkatan risiko putus studi.

2. Kondisi Finansial Sangat Mempengaruhi Kelangsungan Studi: Mahasiswa yang tidak melunasi uang kuliah tepat waktu (Tuition_fees_up_to_date = 0) atau memiliki status penunggak utang (Debtor = 1) mendominasi proporsi angka dropout. Sebaliknya, mahasiswa pemegang beasiswa (Scholarship_holder = 1) cenderung memiliki tingkat penyelesaian studi yang jauh lebih stabil.

3. Faktor Usia Pendaftaran (Age at Enrollment): Mahasiswa yang mendaftar pada usia yang lebih tua (kategori mahasiswa dewasa/pekerja) menunjukkan kerentanan dropout yang lebih tinggi dibandingkan mahasiswa yang masuk langsung setelah lulus pendidikan menengah, diduga karena adanya pembagian fokus antara pekerjaan/keluarga dan akademik.

### Rekomendasi Action Items (Optional)

Guna meminimalkan angka dropout dan mencapai target retensi mahasiswa, berikut beberapa rekomendasi aksi nyata yang dapat diterapkan oleh perusahaan/institusi Edutech:

1. EWS (Early Warning System) Akademis di Semester 1: Membangun sistem peringatan dini yang secara otomatis memberi alert kepada dosen wali/penasihat akademik jika mahasiswa tidak lulus unit mata kuliah minimum atau memperoleh nilai di bawah standar pada evaluasi semester 1.

2. Program Mentoring & Bimbingan Khusus: Menyediakan sesi remedial, kelompok belajar, dan peer-tutoring khusus bagi mahasiswa yang terindikasi mengalami kesulitan akademik pada mata kuliah kritis.

3. Restrukturisasi & Fleksibilitas Skema Pembayaran SPP: Memfasilitasi program cicilan SPP atau bantuan dana darurat bagi mahasiswa penunggak utang (Debtor) agar masalah keuangan tidak langsung menghentikan proses pembelajaran mereka.

4. Perluasan dan Targetisasi Beasiswa: Menambah kuota beasiswa berbasis kebutuhan finansial (need-based scholarship) dan mengalokasikannya secara presisi kepada mahasiswa berisiko tinggi yang menunjukkan komitmen akademik baik.

5. Dukungan Khusus untuk Mahasiswa Non-Tradisional/Dewasa: Menyediakan fleksibilitas waktu kuliah (misalnya kelas malam atau blended learning) serta penyesuaian beban SKS bagi mahasiswa yang masuk di usia lebih dewasa untuk membantu keseimbangan antara akademik dan kehidupan personal/kerja.