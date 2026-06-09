# 🧠 Teen Mental Health Detector
> **Deteksi Risiko Depresi Remaja Berbasis Pola Media Sosial & Indikator Psikologis**

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)
![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Scikit-Learn](https://img.shields.io/badge/Machine%20Learning-Scikit--Learn-orange.svg)

## 📋 Deskripsi Proyek
Proyek ini adalah alat deteksi dini kesehatan mental yang dirancang khusus untuk remaja usia 13-19 tahun. Menggunakan algoritma **Decision Tree Classifier**, model ini menganalisis hubungan antara kebiasaan penggunaan media sosial, durasi tidur, kinerja akademik, dan indikator psikologis (stres, kecemasan, adiksi) untuk memprediksi risiko depresi.

Aplikasi ini dibangun menggunakan **Streamlit** dengan antarmuka yang modern dan interaktif untuk memudahkan proses input dan interpretasi hasil.

## 🚀 Fitur Utama
- **Analisis Prediktif:** Memprediksi kemungkinan risiko depresi berdasarkan 12 parameter input.
- **Skor Risiko Real-time:** Menampilkan probabilitas risiko dalam bentuk gauge interaktif.
- **Indikator Risiko Cepat:** Highlight otomatis untuk faktor-faktor kritis seperti stres tinggi atau kurang tidur.
- **Visualisasi Data:** (Optional) Menyertakan hasil EDA dari proses training model.
- **Antarmuka Modern:** Desain bersih dan responsif yang ramah pengguna.

## 🛠️ Teknologi & Library
- **Bahasa:** Python
- **Framework UI:** Streamlit
- **Machine Learning:** Scikit-Learn (Decision Tree Classifier)
- **Data Manipulation:** Pandas & NumPy
- **Visualisasi:** Seaborn & Matplotlib

## 📊 Dataset
Dataset yang digunakan adalah **Teen Mental Health Dataset** yang terdiri dari 1.200 record data remaja, mencakup variabel seperti:
- Penggunaan media sosial harian
- Platform utama (Instagram/TikTok)
- Jam tidur & Screen time
- Nilai Akademik (GPA)
- Tingkat Stres, Kecemasan, & Adiksi Medsos

## 💻 Cara Menjalankan Secara Lokal

1. **Clone Repositori**
   ```bash
   git clone https://github.com/username/teen-mental-health-detection.git
   cd teen-mental-health-detection
   ```

2. **Instalasi Library**
   Pastikan Anda sudah memiliki Python, lalu jalankan:
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Aplikasi**
   ```bash
   streamlit run app.py
   ```

## 📸 Preview
*(Saran: Masukkan screenshot aplikasi app.py dan visualisasi dari folder visuals di sini)*
- **Dashboard Input:** Antarmuka pengisian data remaja.
- **Hasil Analisis:** Prediksi risiko beserta skor probabilitas.

## ⚠️ Disklaimer
Hasil prediksi dari aplikasi ini **hanya bertujuan untuk kepentingan akademik dan edukasi**, bukan merupakan diagnosis medis resmi. Konsultasikan dengan profesional kesehatan mental (Psikolog/Psikiater) untuk penilaian klinis yang akurat.

---
**Dibuat untuk Mini Project Data Mining**
