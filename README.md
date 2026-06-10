# 🧠 Teen Mental Health Detector

> Mini Project Data Mining — Deteksi risiko depresi pada remaja berbasis pola penggunaan media sosial dan indikator psikologis menggunakan algoritma **Decision Tree Classifier**.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://mental-health-detect.streamlit.app/)

🔗 **Live Demo:** [https://mental-health-detect.streamlit.app/](https://mental-health-detect.streamlit.app/)

---

## 📋 Deskripsi Proyek

Proyek ini bertujuan untuk membangun model klasifikasi yang dapat mendeteksi risiko depresi pada remaja (usia 13–19 tahun) berdasarkan kombinasi faktor perilaku digital, gaya hidup, dan kondisi psikologis. Model dilatih menggunakan algoritma **Decision Tree** dengan penanganan ketidakseimbangan kelas melalui `class_weight='balanced'`.

Hasil model kemudian di-deploy sebagai aplikasi web interaktif menggunakan **Streamlit**, memungkinkan pengguna memasukkan data secara real-time dan mendapatkan prediksi instan.

---

## 📁 Struktur Proyek

```
Teen-Mental-Health-Detection/
├── app.py                              # Aplikasi Streamlit
├── mental_health_classification.ipynb  # Notebook eksplorasi & pelatihan model
├── requirements.txt                    # Dependensi Python
├── data/
│   └── Teen_Mental_Health_Dataset.csv  # Dataset utama
├── models/
│   └── mental_health_model.sav         # Model terlatih (pickle)
└── visualization/
    ├── dashboard.png
    ├── hasil.png
    ├── viz1_distribusi_label.png
    ├── viz2_fitur_vs_target.png
    ├── viz3_heatmap_korelasi.png
    ├── viz4_evaluasi_model.png
    └── viz5_decision_tree.png
```

---

## 🗂️ Dataset

| Atribut                     | Detail                                                                                                    |
| --------------------------- | --------------------------------------------------------------------------------------------------------- |
| **Sumber**                  | [Kaggle — Teenager Mental Health Dataset](https://www.kaggle.com/datasets/algozee/teenager-menthal-healy) |
| **Jumlah Record**           | 1.200 data remaja                                                                                         |
| **Rentang Usia**            | 13 – 19 tahun                                                                                             |
| **Target**                  | `depression_label` (0 = Tidak Depresi, 1 = Depresi)                                                       |
| **Ketidakseimbangan Kelas** | ~97.4% Tidak Depresi · ~2.6% Depresi                                                                      |

### Fitur Input (12 Atribut)

| No  | Fitur                      | Tipe        | Deskripsi                                       |
| --- | -------------------------- | ----------- | ----------------------------------------------- |
| 1   | `age`                      | Numerik     | Usia remaja (13–19)                             |
| 2   | `gender`                   | Kategorikal | Jenis kelamin (0=Perempuan, 1=Laki-laki)        |
| 3   | `daily_social_media_hours` | Numerik     | Jam penggunaan media sosial per hari            |
| 4   | `platform_usage`           | Kategorikal | Platform utama (Instagram/TikTok/Keduanya)      |
| 5   | `sleep_hours`              | Numerik     | Durasi tidur per malam                          |
| 6   | `screen_time_before_sleep` | Numerik     | Screen time sebelum tidur (jam)                 |
| 7   | `academic_performance`     | Numerik     | Nilai akademik / GPA (2.0–4.0)                  |
| 8   | `physical_activity`        | Numerik     | Aktivitas fisik harian (jam)                    |
| 9   | `social_interaction_level` | Kategorikal | Tingkat interaksi sosial (Rendah/Sedang/Tinggi) |
| 10  | `stress_level`             | Numerik     | Tingkat stres (1–10)                            |
| 11  | `anxiety_level`            | Numerik     | Tingkat kecemasan (1–10)                        |
| 12  | `addiction_level`          | Numerik     | Tingkat adiksi media sosial (1–10)              |

---

## 📊 Visualisasi & Analisis Data

### Viz 1 — Distribusi Label Depresi

Dataset menunjukkan ketidakseimbangan kelas yang signifikan: **97.4%** data berlabel _Tidak Depresi_ dan hanya **2.6%** berlabel _Depresi_. Ketidakseimbangan ini ditangani dengan parameter `class_weight='balanced'` pada model.

![Distribusi Label Depresi](visualization/viz1_distribusi_label.png)

---

### Viz 2 — Distribusi Fitur Kunci Berdasarkan Label

Box plot menunjukkan perbedaan distribusi yang jelas antara kelompok depresi dan tidak depresi pada tiga fitur utama: **Tingkat Stres**, **Tingkat Kecemasan**, dan **Jam Media Sosial/Hari**. Kelompok depresi secara konsisten memiliki nilai yang lebih tinggi pada ketiga fitur tersebut.

![Distribusi Fitur vs Target](visualization/viz2_fitur_vs_target.png)

---

### Viz 3 — Heatmap Korelasi Fitur Numerik

Heatmap korelasi memperlihatkan bahwa **`stress_level`** (+0.17) dan **`anxiety_level`** (+0.17) memiliki korelasi positif tertinggi terhadap `depression_label`, sementara **`sleep_hours`** (−0.19) memiliki korelasi negatif terkuat — tidur yang cukup berkaitan erat dengan tidak adanya depresi.

![Heatmap Korelasi](visualization/viz3_heatmap_korelasi.png)

---

### Viz 4 — Evaluasi Model Decision Tree

Model mencapai performa yang sangat baik dengan **confusion matrix nol kesalahan** pada data uji (234 true negative + 6 true positive). Feature importance menunjukkan **`stress_level`** sebagai fitur paling dominan, diikuti **`sleep_hours`** dan **`anxiety_level`**.

![Evaluasi Model](visualization/viz4_evaluasi_model.png)

---

### Viz 5 — Struktur Decision Tree

Visualisasi pohon keputusan (max_depth=3) memperlihatkan jalur keputusan model. Root node menggunakan `stress_level ≤ 0.611` sebagai split utama, diikuti `sleep_hours` dan `anxiety_level` pada level berikutnya.

![Struktur Decision Tree](visualization/viz5_decision_tree.png)

---

## 🖥️ Tampilan Aplikasi

### Dashboard Utama

Antarmuka aplikasi menampilkan sidebar input interaktif di sebelah kiri dan ringkasan parameter di area utama. Semua input dapat disesuaikan secara real-time sebelum melakukan prediksi.

![Dashboard](visualization/dashboard.png)

---

### Hasil Analisis & Prediksi

Setelah tombol **Analisis Sekarang** ditekan, sistem menampilkan hasil klasifikasi beserta probabilitas risiko depresi, progress bar skor risiko, dan interpretasi faktor-faktor yang berkontribusi.

![Hasil Prediksi](visualization/hasil.png)

---

## ⚙️ Instalasi & Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/bintangarama/Teen-Mental-Health-Detection.git
cd Teen-Mental-Health-Detection
```

### 2. Install Dependensi

```bash
pip install -r requirements.txt
```

**Dependensi:**

```
streamlit
pandas
numpy
scikit-learn
seaborn
matplotlib
```

### 3. Latih Model

Buka dan jalankan seluruh notebook:

```bash
jupyter notebook mental_health_classification.ipynb
```

> Pilih **Restart & Run All** — notebook akan menghasilkan file `models/mental_health_model.sav` secara otomatis.

### 4. Jalankan Aplikasi

```bash
streamlit run app.py
```

Aplikasi akan terbuka di browser pada `http://localhost:8501`.

---

## 🔬 Metodologi

```
Dataset (1.200 records)
        │
        ▼
Preprocessing
  ├─ Label encoding (gender, platform, social_interaction)
  ├─ Normalisasi fitur numerik (MinMaxScaler)
  └─ Penanganan class imbalance (class_weight='balanced')
        │
        ▼
Split Data
  ├─ Training set : 80% (960 records)
  └─ Test set     : 20% (240 records)
        │
        ▼
Decision Tree Classifier
  ├─ criterion     = 'gini'
  ├─ class_weight  = 'balanced'
  └─ random_state  = 42
        │
        ▼
Evaluasi Model
  ├─ Confusion Matrix
  ├─ Feature Importance
  └─ Classification Report
        │
        ▼
Deployment (Streamlit)
```

---

## 📈 Hasil Performa Model

| Metrik                                    | Nilai           |
| ----------------------------------------- | --------------- |
| **True Negative** (Tidak Depresi — benar) | 234             |
| **True Positive** (Depresi — benar)       | 6               |
| **False Positive**                        | 0               |
| **False Negative**                        | 0               |
| **Fitur Terpenting #1**                   | `stress_level`  |
| **Fitur Terpenting #2**                   | `sleep_hours`   |
| **Fitur Terpenting #3**                   | `anxiety_level` |

---

## ⚠️ Disclaimer

> Hasil prediksi dari aplikasi ini **hanya untuk tujuan akademik** dalam konteks Mini Project Data Mining dan **bukan merupakan diagnosis medis**. Untuk penilaian klinis yang akurat, konsultasikan dengan psikolog atau profesional kesehatan mental yang terlisensi.

---
