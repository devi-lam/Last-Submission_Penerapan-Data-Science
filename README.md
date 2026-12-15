# Proyek Akhir: Menyelesaikan Permasalahan Perusahaan Edutech

## Business Understanding

Lembaga Pendidikan Tinggi / Edutech menghadapi tantangan besar terkait tingginya tingkat *student attrition* (mahasiswa yang tidak menyelesaikan studinya/keluar sebelum lulus). Fenomena *dropout* ini tidak hanya berdampak negatif pada reputasi akademis institusi, tetapi juga secara langsung mengurangi pendapatan jangka panjang perusahaan. Oleh karena itu, diperlukan pendekatan berbasis data (*data-driven*) untuk memprediksi potensi *dropout* secara lebih awal agar langkah preventif dan intervensi yang tepat dapat segera dilakukan.

### Permasalahan Bisnis

1. **Tingginya Tingkat Dropout Mahasiswa:** Fenomena mahasiswa yang berhenti sebelum menyelesaikan studi berdampak pada reputasi akademik dan pendapatan institusi. Perlu diketahui sejauh mana masalah ini terjadi serta karakteristik mahasiswa yang berisiko mengalami *dropout*.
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
- **Versi Python:** Proyek ini dikembangkan dan diuji dengan **Python 3.11**. Gunakan Python 3.11 agar environment sesuai dengan konfigurasi proyek.

### Setup Environment dan Instalasi Dependency

Jalankan semua perintah berikut dari direktori utama proyek (folder yang berisi `app.py`, `data.csv`, `requirements.txt`, dan folder `model`).

#### Windows (PowerShell)

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Jika kebijakan PowerShell memblokir aktivasi virtual environment, gunakan prompt Command Prompt (`cmd.exe`) dengan perintah berikut:

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

#### Linux atau macOS

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Menjalankan Dashboard dan Prediksi

`app.py` merupakan berkas Streamlit yang sekaligus menampilkan dashboard prediksi dan menjalankan proses prediksi risiko *dropout*. Setelah virtual environment aktif dan dependency berhasil dipasang, jalankan:

```bash
python -m streamlit run app.py
```

Buka alamat lokal yang ditampilkan terminal, biasanya `http://localhost:8501`. Pastikan berkas `data.csv` dan model `model/logistic_regression_model.pkl` tersedia pada lokasi yang disebutkan karena `app.py` membacanya secara relatif terhadap lokasi berkas tersebut.

Untuk menghentikan aplikasi, tekan `Ctrl+C` pada terminal.

## Deployment Streamlit Community Cloud

1. Unggah proyek ke repository GitHub yang berisi `app.py`, `data.csv`, `requirements.txt`, dan folder `model` dengan berkas `model/logistic_regression_model.pkl`.
2. Buka [Streamlit Community Cloud](https://share.streamlit.io/) dan masuk dengan akun GitHub.
3. Pilih **Deploy an app**, lalu isi:
   - Repository: repository GitHub proyek ini
   - Branch: branch utama, misalnya `main`
   - Main file path: `app.py`
4. Tekan **Deploy**. Streamlit akan menginstal dependency dari `requirements.txt` dan menjalankan `app.py`.

Karena file model dan dataset dibaca menggunakan path relatif terhadap `app.py`, aplikasi dapat dijalankan baik secara lokal maupun pada Streamlit Community Cloud tanpa perubahan path.

## Link Streamlit
[student-dropout-streamlit](https://student-dropout-detection.streamlit.app/)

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

[link dashboard](https://datastudio.google.com/reporting/c3c4899b-3611-477c-8c86-20bfdcadd431)



## Conclusion

### Ringkasan Temuan Utama

Analisis pada 4.424 mahasiswa menunjukkan bahwa 1.421 mahasiswa (32,1%) berstatus dropout. Temuan berikut merupakan asosiasi pada data historis, bukan bukti hubungan sebab-akibat:

1. **Performa akademik semester 1 dan 2 adalah indikator risiko paling kuat.** Rata-rata nilai mahasiswa dropout adalah 7,26 pada semester 1 dan 5,90 pada semester 2, sedangkan mahasiswa non-dropout memiliki rata-rata 12,24 dan 12,28. Selisih yang besar ini menunjukkan bahwa ketidakmampuan memperoleh nilai yang memadai tidak hanya menjadi gejala, tetapi juga dapat menandai akumulasi kesulitan belajar. Mahasiswa yang tidak menyetujui unit mata kuliah pada semester awal berisiko lebih tinggi karena tertinggal dari progres studi, sehingga beban kuliah berikutnya semakin sulit diselesaikan.

2. **Kondisi finansial berhubungan kuat dengan kelangsungan studi.** Tingkat dropout mencapai 86,6% pada mahasiswa yang belum melunasi SPP tepat waktu (`Tuition_fees_up_to_date = 0`) dan 62,0% pada mahasiswa yang memiliki tunggakan (`Debtor = 1`). Sebaliknya, tingkat dropout hanya 12,2% pada pemegang beasiswa (`Scholarship_holder = 1`). Ini mengindikasikan bahwa hambatan pembayaran dapat langsung mengganggu keberlangsungan kuliah, sedangkan beasiswa berfungsi sebagai penyangga finansial sekaligus mengurangi tekanan untuk berhenti studi.

3. **Mahasiswa yang mendaftar pada usia lebih tua memiliki risiko lebih tinggi.** Rata-rata usia mahasiswa dropout adalah 26,07 tahun, dibandingkan 21,94 tahun pada mahasiswa non-dropout. Perbedaan ini kemungkinan mencerminkan tuntutan kerja, keluarga, dan waktu yang lebih terbatas untuk belajar. Namun, usia bukan penyebab langsung; institusi perlu memeriksa apakah mahasiswa dewasa mendapatkan fleksibilitas jadwal dan beban studi yang sesuai.

4. **Profil risiko perlu dibaca secara gabungan, bukan berdasarkan satu faktor.** Mahasiswa dengan nilai rendah, nol unit mata kuliah yang disetujui, pembayaran SPP tidak lancar, dan tanpa beasiswa perlu diprioritaskan untuk intervensi. Sebaliknya, nilai akademik yang baik dapat menurunkan risiko meskipun mahasiswa menghadapi kendala finansial atau usia yang lebih tua.

### Performa Model

Prototipe aplikasi menggunakan **Logistic Regression** sebagai model utama. Data training difilter hanya untuk status `Dropout` dan `Graduate`; data `Enrolled` disimpan terpisah dan tidak dilibatkan dalam training. Pada data uji berjumlah 726 mahasiswa (20% data dengan pembagian stratifikasi), model memperoleh:

- **Accuracy: 92,42%** — sekitar 92 dari 100 prediksi sesuai dengan status aktual.
- **Precision untuk dropout: 91,64%** — dari seluruh mahasiswa yang diprediksi dropout, sekitar 92% memang benar-benar dropout.
- **Recall untuk dropout: 88,73%** — model berhasil mendeteksi sekitar 89% dari seluruh mahasiswa dropout aktual.
- **F1-score untuk dropout: 90,16%** — keseimbangan antara precision dan recall untuk kelas dropout.

Untuk kebutuhan *early warning system*, recall sangat penting karena kegagalan mendeteksi mahasiswa berisiko dapat membuat institusi melewatkan kesempatan untuk membantu. Pada data uji yang telah difilter, Logistic Regression menghasilkan recall dropout 88,73%, sedikit lebih tinggi daripada Random Forest (87,32%). Precision Logistic Regression juga tinggi (91,64%), sehingga model tetap seimbang dalam menangkap risiko tanpa terlalu banyak menghasilkan sinyal peringatan palsu.

### Fitur Paling Berpengaruh

Analisis **feature importance Random Forest** pada data training yang telah difilter menunjukkan bahwa sepuluh fitur paling berpengaruh menyumbang sekitar 40,2% dari total kepentingan model. Fitur teratas adalah:

| Peringkat | Fitur | Nilai kepentingan |
|---|---|---:|
| 1 | Nilai semester 2 (`Curricular_units_2nd_sem_grade`) | 0,0930 |
| 2 | Nilai semester 1 (`Curricular_units_1st_sem_grade`) | 0,0662 |
| 3 | Nol unit mata kuliah disetujui pada semester 2 (`approved_0`) | 0,0469 |
| 4 | SPP lunas tepat waktu (`Tuition_fees_up_to_date_1`) | 0,0407 |
| 5 | SPP tidak lunas tepat waktu (`Tuition_fees_up_to_date_0`) | 0,0356 |
| 6 | Nol unit mata kuliah disetujui pada semester 1 (`approved_0`) | 0,0288 |
| 7 | Enam unit mata kuliah disetujui pada semester 2 (`approved_6`) | 0,0266 |
| 8 | Enam unit mata kuliah disetujui pada semester 1 (`approved_6`) | 0,0247 |
| 9 | Nilai masuk (`Admission_grade`) | 0,0206 |
| 10 | Nilai kualifikasi sebelumnya (`Previous_qualification_grade`) | 0,0192 |

Hasil ini menegaskan bahwa performa semester berjalan adalah sinyal paling dini dan paling informatif. Nilai dan jumlah unit yang disetujui menunjukkan apakah mahasiswa mampu mengikuti ritme akademik. Status pembayaran SPP juga penting karena mengungkap hambatan finansial yang dapat menghentikan proses belajar. Nilai masuk dan nilai kualifikasi sebelumnya berfungsi sebagai konteks kesiapan awal, tetapi pengaruhnya lebih kecil dibandingkan perkembangan akademik setelah mahasiswa mulai kuliah.

### Implikasi untuk Pengambilan Keputusan

Institusi sebaiknya menggunakan model sebagai alat untuk memprioritaskan pemeriksaan dan dukungan, bukan untuk memutuskan mahasiswa harus dikeluarkan. Mahasiswa dengan probabilitas risiko tinggi perlu diperiksa lebih lanjut oleh dosen pembimbing dan bagian keuangan. Intervensi paling efektif dilakukan segera setelah nilai semester 1 atau progres unit mata kuliah menunjukkan penurunan, lalu dipantau kembali pada semester 2. Karena model dapat menghasilkan sinyal palsu, keputusan akhir tetap perlu mempertimbangkan konteks mahasiswa seperti kondisi keluarga, pekerjaan, dan dukungan sosial.

### Rekomendasi Action Items

Prioritas berikut ditentukan dari besarnya risiko pada segmen data. Ambang batas yang digunakan adalah **pemicu intervensi**, bukan jaminan bahwa mahasiswa akan berhenti atau lulus.

#### 1. Prioritas Tinggi — Aktifkan Early Warning System (EWS) setelah evaluasi Semester 1

- **Dasar data:** Pada Semester 1, mahasiswa yang menyetujui maksimal 2 unit mata kuliah (`approved <= 2`) memiliki tingkat dropout 77,1% (775 dari 1.005 mahasiswa). Mahasiswa dengan nilai rata-rata maksimal 10 (`grade <= 10`) memiliki tingkat dropout 78,7% (630 dari 801 mahasiswa).
- **Tindakan:** Gunakan dua pemicu otomatis. Mahasiswa masuk daftar risiko jika memenuhi salah satu kondisi: `approved <= 2` atau `grade <= 10`. Sistem harus mengirim notifikasi ke dosen pembimbing dan tim akademik setelah hasil evaluasi semester tersedia.
- **Implementasi:** Buat aturan di sistem akademik, tetapkan SLA kontak awal maksimal 3 hari kerja, lalu catat hasil pemeriksaan melalui dashboard. Dosen pembimbing perlu memeriksa apakah kesulitan berasal dari mata kuliah tertentu, kehadiran, atau beban studi sebelum menentukan bantuan.
- **Indikator keberhasilan:** persentase mahasiswa berisiko yang berhasil dikontak dalam 3 hari; persentase yang menyusun rencana akademik; perubahan nilai atau jumlah unit disetujui pada evaluasi berikutnya; serta penurunan dropout pada segmen yang mendapat intervensi.

#### 2. Prioritas Tinggi — Berikan intervensi akademik terarah bagi mahasiswa dengan sinyal ganda

- **Dasar data:** Mahasiswa dengan `approved <= 2` dan `grade <= 10` pada Semester 1 memiliki tingkat dropout 79,3% (624 dari 787 mahasiswa). Pada Semester 2, mahasiswa dengan `approved <= 2` memiliki tingkat dropout 78,6% (929 dari 1.182 mahasiswa).
- **Tindakan:** Berikan remedial, peer-tutoring, dan peninjauan beban SKS selama 4–8 minggu. Prioritas pertama diberikan kepada mata kuliah yang belum disetujui atau memiliki nilai terendah, bukan kepada seluruh mata kuliah secara seragam.
- **Implementasi:** Setiap mahasiswa memperoleh rencana tindakan yang mencantumkan mata kuliah target, jadwal bimbingan, capaian mingguan, dan penanggung jawab. Setelah 4 minggu, tim menilai apakah mahasiswa sudah menunjukkan peningkatan; jika belum, eskalasikan ke konseling akademik atau penyesuaian beban studi.
- **Indikator keberhasilan:** jumlah mata kuliah yang berhasil disetujui pada evaluasi berikutnya, kenaikan nilai, tingkat kehadiran bimbingan, dan proporsi mahasiswa yang kembali ke tingkat risiko lebih rendah.

#### 3. Prioritas Tinggi — Gabungkan bantuan pembayaran dengan pemantauan akademik

- **Dasar data:** Mahasiswa dengan `approved <= 2` pada Semester 1 dan `Tuition_fees_up_to_date = 0` memiliki tingkat dropout 97,1% (267 dari 275 mahasiswa). Segmen ini sangat kecil tetapi risiko dropout-nya paling tinggi.
- **Tindakan:** Jangan menunggu mahasiswa menunggak lebih lama. Saat segmen tersebut terdeteksi, tawarkan skema cicilan, bantuan dana darurat, atau penjadwalan ulang pembayaran, sekaligus memasukkan mahasiswa ke program akademik pada Action Item 2.
- **Implementasi:** Buat alur 48 jam yang melibatkan bagian keuangan dan dosen pembimbing. Bagian keuangan memverifikasi kemampuan bayar dan menawarkan opsi pembayaran; tim akademik memeriksa beban studi. Keputusan bantuan harus dicatat agar tidak bersifat manual atau tidak konsisten.
- **Indikator keberhasilan:** persentase segmen yang menerima opsi pembayaran dalam 48 jam; persentase yang kembali memiliki status pembayaran tepat waktu; serta dropout pada segmen ini dibandingkan dengan baseline 97,1%.

#### 4. Prioritas Menengah — Targetkan beasiswa need-based pada kelompok berisiko finansial

- **Dasar data:** Mahasiswa yang memiliki tunggakan (`Debtor = 1`) dan belum melunasi SPP tepat waktu (`Tuition_fees_up_to_date = 0`) memiliki tingkat dropout 87,4% (215 dari 246 mahasiswa). Sementara itu, tingkat dropout pemegang beasiswa hanya 12,2%, sehingga bantuan finansial dapat menjadi dukungan yang relevan meskipun hasil ini belum membuktikan sebab-akibat.
- **Tindakan:** Gunakan kriteria kebutuhan finansial dan risiko akademik untuk menentukan penerima beasiswa darurat. Prioritas diberikan pada segmen `Debtor = 1` dan `Tuition_fees_up_to_date = 0`, terutama jika juga memenuhi pemicu akademik `approved <= 2`.
- **Implementasi:** Buat kuota beasiswa darurat dengan proses pengajuan sederhana, verifikasi pendapatan atau status tunggakan, serta batas waktu keputusan. Pastikan bantuan disertai monitoring akademik agar penerima tidak hanya memperoleh dukungan biaya tetapi juga bantuan belajar.
- **Indikator keberhasilan:** jumlah penerima yang tetap terdaftar pada semester berikutnya, perubahan status pembayaran, dan perbandingan dropout penerima beasiswa dengan kelompok berisiko yang tidak menerima bantuan.

#### 5. Prioritas Menengah — Sediakan dukungan fleksibel bagi mahasiswa usia 26 tahun ke atas

- **Dasar data:** Mahasiswa berusia minimal 26 tahun saat mendaftar memiliki tingkat dropout 55,9% (584 dari 1.045 mahasiswa), lebih tinggi daripada rata-rata populasi 32,1%.
- **Tindakan:** Tawarkan kelas malam atau blended learning, pilihan beban SKS yang lebih fleksibel, dan jadwal konseling yang dapat diakses di luar jam kerja. Dukungan ini tidak boleh diberikan hanya berdasarkan usia; mahasiswa perlu dinilai juga dari performa akademik dan kondisi kerja/keluarga.
- **Implementasi:** Saat registrasi atau setelah pemicu EWS, tanyakan kebutuhan jadwal dan tanggung jawab pekerjaan/keluarga. Berikan opsi jadwal yang tersedia dan evaluasi setelah satu semester apakah beban studi dapat ditingkatkan atau tetap disesuaikan.
- **Indikator keberhasilan:** tingkat retensi mahasiswa usia 26+ yang menggunakan dukungan fleksibel, tingkat kehadiran, dan perubahan performa akademik dibandingkan dengan kelompok usia yang sama tanpa dukungan.
