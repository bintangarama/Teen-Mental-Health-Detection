
# ============================================================
# app.py  – Teen Mental Health Detector
# Style: Native Streamlit components only (no custom CSS/HTML)
# Icons: Material Icons via :material/icon_name: syntax
# ============================================================

import streamlit as st
import pickle
import numpy as np
import time

st.set_page_config(
    page_title="Teen Mental Health Detector",
    page_icon=":material/psychology:",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Load Model ───────────────────────────────────────────────
@st.cache_resource
def load_model():
    try:
        with open("models/mental_health_model.sav", "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return None

model = load_model()

# ── Helpers ──────────────────────────────────────────────────
def encode_input(age, gender, daily_sm, platform, sleep_h,
                 screen_t, gpa, activity, social, stress, anxiety, addiction):
    g = 1 if gender == "Laki-laki" else 0
    p = {"Instagram": 0, "TikTok": 1, "Keduanya (Both)": 2}[platform]
    s = {"Rendah": 0, "Sedang": 1, "Tinggi": 2}[social]
    return np.array([[age, g, daily_sm, p, sleep_h, screen_t,
                      gpa, activity, s, stress, anxiety, addiction]])

# ── App Header ───────────────────────────────────────────────
st.title(":material/psychology: Teen Mental Health Detector")
st.caption(
    "Deteksi risiko depresi remaja berbasis pola penggunaan media sosial & indikator psikologis  \n"
    ":material/bar_chart: Data Mining · Decision Tree Classifier"
)
st.divider()

if model is None:
    st.error(
        "**Model tidak ditemukan.**  \n"
        "Jalankan notebook `mental_health_classification.ipynb` (Restart & Run All) "
        "untuk menghasilkan `mental_health_model.sav`, lalu refresh halaman ini.",
        icon=":material/error:",
    )
    st.stop()

# ── SIDEBAR ──────────────────────────────────────────────────
with st.sidebar:
    st.header(":material/edit_note: Input Data Remaja")
    st.caption("Isi semua parameter, lalu klik **Analisis Sekarang**.")

    st.subheader(":material/person: Identitas")
    age    = st.slider("Usia", 13, 19, 16, format="%d tahun")
    gender = st.radio("Jenis Kelamin", ["Laki-laki", "Perempuan"], horizontal=True)

    st.divider()
    st.subheader(":material/smartphone: Kebiasaan Digital")
    daily_sm = st.slider("Jam Medsos / Hari", 0.0, 8.0, 4.0, 0.1, format="%.1f jam")
    platform = st.selectbox("Platform Utama", ["Instagram", "TikTok", "Keduanya (Both)"])
    screen_t = st.slider("Screen Time Sebelum Tidur", 0.0, 3.0, 1.5, 0.1, format="%.1f jam")

    st.divider()
    st.subheader(":material/directions_run: Gaya Hidup")
    sleep_h  = st.slider("Durasi Tidur", 4.0, 9.0, 7.0, 0.1, format="%.1f jam")
    activity = st.slider("Aktivitas Fisik", 0.0, 2.0, 1.0, 0.1, format="%.1f jam/hari")
    social   = st.select_slider(
        "Interaksi Sosial",
        options=["Rendah", "Sedang", "Tinggi"],
        value="Sedang",
    )

    st.divider()
    st.subheader(":material/school: Akademik & Mental")
    gpa       = st.slider("Nilai Akademik (GPA)", 2.0, 4.0, 3.0, 0.01, format="%.2f")
    stress    = st.slider("Tingkat Stres",     1, 10, 5, format="%d/10")
    anxiety   = st.slider("Tingkat Kecemasan", 1, 10, 5, format="%d/10")
    addiction = st.slider("Adiksi Medsos",     1, 10, 5, format="%d/10")

    st.divider()
    predict_btn = st.button(
        ":material/search: Analisis Sekarang",
        use_container_width=True,
        type="primary",
    )

# ── MAIN LAYOUT ───────────────────────────────────────────────
col_l, col_r = st.columns(2, gap="large")

# ── Kolom Kiri: Ringkasan Parameter & Indikator Cepat ────────
with col_l:
    st.subheader(":material/list_alt: Ringkasan Parameter")
    rows = {
        "Usia":                 f"{age} tahun",
        "Jenis Kelamin":        gender,
        "Jam Medsos / Hari":    f"{daily_sm:.1f} jam",
        "Platform Utama":       platform,
        "Durasi Tidur":         f"{sleep_h:.1f} jam",
        "Screen Sebelum Tidur": f"{screen_t:.1f} jam",
        "GPA":                  f"{gpa:.2f}",
        "Aktivitas Fisik":      f"{activity:.1f} jam/hari",
        "Interaksi Sosial":     social,
        "Tingkat Stres":        f"{stress}/10",
        "Tingkat Kecemasan":    f"{anxiety}/10",
        "Adiksi Medsos":        f"{addiction}/10",
    }
    for key, val in rows.items():
        c1, c2 = st.columns([2, 1])
        c1.write(key)
        c2.write(f"**{val}**")

    st.divider()
    st.subheader(":material/bolt: Indikator Risiko Cepat")
    any_risk = False
    if stress >= 7:
        st.warning("Stres Tinggi", icon=":material/sentiment_very_dissatisfied:")
        any_risk = True
    if anxiety >= 7:
        st.warning("Kecemasan Tinggi", icon=":material/sentiment_very_dissatisfied:")
        any_risk = True
    if sleep_h < 6:
        st.warning("Kurang Tidur", icon=":material/bedtime:")
        any_risk = True
    if daily_sm >= 6:
        st.warning("Penggunaan Medsos Berlebih", icon=":material/phone_android:")
        any_risk = True
    if activity < 0.5:
        st.warning("Kurang Aktivitas Fisik", icon=":material/directions_walk:")
        any_risk = True
    if not any_risk:
        st.success("Pola Hidup Baik — tidak ada faktor risiko dominan.", icon=":material/check_circle:")

# ── Kolom Kanan: Hasil Prediksi ───────────────────────────────
with col_r:
    st.subheader(":material/analytics: Hasil Analisis")

    if predict_btn:
        with st.spinner("Menganalisis pola data..."):
            time.sleep(0.5)

        X     = encode_input(age, gender, daily_sm, platform, sleep_h,
                             screen_t, gpa, activity, social, stress, anxiety, addiction)
        pred  = model.predict(X)[0]
        proba = model.predict_proba(X)[0]
        p_ok  = proba[0]
        p_risk= proba[1]
        pct   = int(p_risk * 100)

        # ── Result banner
        if pred == 0:
            st.success(
                "**Tidak Terindikasi Depresi**  \n"
                "Berdasarkan data yang dimasukkan, remaja ini tidak menunjukkan "
                "pola yang mengindikasikan risiko depresi secara signifikan.",
                icon=":material/check_circle:",
            )
        else:
            st.error(
                "**Terindikasi Risiko Depresi**  \n"
                "Pola data menunjukkan indikasi risiko depresi. "
                "Sangat disarankan berkonsultasi dengan psikolog atau konselor.",
                icon=":material/warning:",
            )

        # ── Dual metric
        st.divider()
        st.subheader(":material/trending_up: Skor Risiko Depresi")
        m1, m2 = st.columns(2)
        with m1:
            st.metric("Probabilitas Normal",  f"{p_ok   * 100:.1f}%")
        with m2:
            delta_label = "Perlu Perhatian" if p_risk > 0.5 else "Aman"
            st.metric(
                "Probabilitas Depresi",
                f"{p_risk * 100:.1f}%",
                delta=delta_label,
                delta_color="inverse",
            )

        st.progress(pct, text=f":material/speed: Risiko Depresi: **{pct}%**")

        # ── Interpretasi faktor risiko
        st.divider()
        st.subheader(":material/lightbulb: Interpretasi Faktor Risiko")
        notes = []
        if stress >= 7:    notes.append("Tingkat stres tinggi — faktor risiko utama depresi pada remaja.")
        if anxiety >= 7:   notes.append("Kecemasan tinggi berkorelasi langsung dengan risiko depresi.")
        if sleep_h < 6:    notes.append("Kurang tidur (<6 jam) memperburuk kondisi kesehatan mental.")
        if daily_sm >= 6:  notes.append("Penggunaan medsos berlebih (≥6 jam) dapat memperparah isolasi sosial.")
        if activity < 0.5: notes.append("Aktivitas fisik rendah berkaitan dengan risiko depresi lebih tinggi.")
        if not notes:       notes.append("Tidak ada faktor risiko dominan yang terdeteksi dari data ini.")

        for note in notes:
            st.info(note, icon=":material/info:")

    else:
        # ── Placeholder sebelum prediksi
        st.info(
            "Lengkapi parameter di sidebar kiri, lalu klik **Analisis Sekarang** "
            "untuk melihat hasil prediksi.",
            icon=":material/biotech:",
        )

        st.divider()
        st.subheader(":material/info: Tentang Model")
        info = {
            "Algoritma":       "Decision Tree Classifier",
            "Training Data":   "1.200 data remaja (13–19 tahun)",
            "Fitur Input":     "12 atribut perilaku & psikologis",
            "Kelas Output":    "Depresi / Tidak Depresi",
            "Class Imbalance": "Ditangani dengan class_weight='balanced'",
        }
        for k, v in info.items():
            c1, c2 = st.columns([2, 1])
            c1.write(k)
            c2.write(f"**{v}**")

# ── Footer ────────────────────────────────────────────────────
st.divider()
st.caption(
    "Mini Project Data Mining · Decision Tree Classifier · "
    "Teen Mental Health Dataset (1.200 records)  \n"
    ":material/warning: *Hasil prediksi ini hanya untuk tujuan akademik, bukan diagnosis medis. "
    "Konsultasikan dengan profesional kesehatan mental untuk penilaian klinis.*"
)
