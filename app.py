
# ============================================================
# app.py v2 - Teen Mental Health Detector
# Style: Claude-inspired (warm light theme, clean typography)
# ============================================================

import streamlit as st
import pickle
import numpy as np
import pandas as pd
import time

st.set_page_config(
    page_title="Teen Mental Health Detector",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* ── Base ── */
    html, body, [class*="css"] { font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif; }
    .stApp           { background: #F5F0E8; }
    .block-container { padding: 2rem 2.5rem 2rem !important; max-width: 1200px; }

    /* ── Sidebar ── */
    [data-testid="stSidebar"] {
        background: #EDE8DF !important;
        border-right: 1px solid #D9D3C7;
    }
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span { color: #3D3530 !important; font-size: .85rem !important; }
    [data-testid="stSidebar"] h3 {
        color: #7C6F5E !important; font-size: .7rem !important; font-weight: 700 !important;
        text-transform: uppercase; letter-spacing: 1.2px; margin-bottom: 8px !important;
    }
    [data-testid="stSidebar"] .stRadio div label span { color: #3D3530 !important; }
    [data-testid="stSidebar"] .stSlider [data-testid="stTickBarMin"],
    [data-testid="stSidebar"] .stSlider [data-testid="stTickBarMax"] { color: #9C8F7F !important; }

    /* ── Sidebar divider ── */
    [data-testid="stSidebar"] hr { border-color: #D9D3C7 !important; }

    /* ── Button ── */
    .stButton > button {
        background: #CC6B2C !important; color: #fff !important;
        border: none !important; border-radius: 8px !important;
        font-weight: 600 !important; font-size: .9rem !important;
        padding: .65rem 1rem !important;
        box-shadow: 0 2px 8px rgba(204,107,44,.3) !important;
        transition: all .2s !important;
    }
    .stButton > button p {
        color: #fff !important;
        font-weight: 700 !important;
    }
    .stButton > button:hover  { background: #B85A20 !important; transform: translateY(-1px) !important; box-shadow: 0 4px 14px rgba(204,107,44,.4) !important; }
    .stButton > button:active { transform: none !important; }

    /* ── Metric ── */
    [data-testid="metric-container"] {
        background: #fff; border: 1px solid #E5DDD2; border-radius: 10px; padding: 14px 18px;
        box-shadow: 0 1px 4px rgba(0,0,0,.05);
    }
    [data-testid="metric-container"] label { color: #7C6F5E !important; font-size: .76rem !important; }
    [data-testid="metric-container"] [data-testid="stMetricValue"] { color: #1A1410 !important; font-size: 1.5rem !important; font-weight: 700 !important; }

    /* ── Custom cards ── */
    .claude-card {
        background: #fff; border: 1px solid #E5DDD2; border-radius: 12px;
        padding: 24px; margin-bottom: 16px; box-shadow: 0 1px 4px rgba(0,0,0,.06);
    }
    .claude-card-title {
        font-size: .68rem; font-weight: 700; text-transform: uppercase;
        letter-spacing: 1.3px; color: #9C8F7F;
        border-bottom: 1px solid #F0EBE3; padding-bottom: 8px; margin-bottom: 14px;
    }

    /* ── Header ── */
    .app-header {
        display: flex; align-items: center; gap: 16px;
        padding: 0 0 28px; border-bottom: 1px solid #E5DDD2; margin-bottom: 28px;
    }
    .app-header .icon-wrap {
        width: 52px; height: 52px; border-radius: 14px;
        background: linear-gradient(135deg, #CC6B2C, #E8913C);
        display: flex; align-items: center; justify-content: center;
        font-size: 1.6rem; box-shadow: 0 4px 12px rgba(204,107,44,.25); flex-shrink: 0;
    }
    .app-header h1 { color: #1A1410; font-size: 1.4rem; font-weight: 700; margin: 0; }
    .app-header p  { color: #7C6F5E; font-size: .85rem; margin: 4px 0 0; }
    .app-header .badge {
        display: inline-block; background: #FDF3EA; border: 1px solid #F0D5B5;
        border-radius: 20px; padding: 3px 10px; font-size: .7rem;
        color: #A0521E; font-weight: 600; margin-top: 6px;
    }

    /* ── Param rows ── */
    .param-row { display:flex; justify-content:space-between; padding:8px 0; border-bottom:1px solid #F0EBE3; font-size:.84rem; }
    .param-row:last-child { border-bottom: none; }
    .param-key { color: #7C6F5E; }
    .param-val { color: #1A1410; font-weight: 600; }

    /* ── Chips ── */
    .chip      { display:inline-flex; align-items:center; gap:5px; background:#FEF3C7; border:1px solid #FCD34D; border-radius:6px; padding:4px 10px; font-size:.78rem; color:#92400E; font-weight:600; margin:3px; }
    .chip.ok   { background:#D1FAE5; border-color:#6EE7B7; color:#065F46; }
    .chip.warn { background:#FEF3C7; border-color:#FCD34D; color:#92400E; }
    .chip.risk { background:#FEE2E2; border-color:#FCA5A5; color:#991B1B; }

    /* ── Result banners ── */
    .result-safe {
        background: #D1FAE5; border: 1.5px solid #34D399; border-radius: 12px;
        padding: 20px 24px; animation: fadeUp .35s ease;
    }
    .result-danger {
        background: #FEE2E2; border: 1.5px solid #F87171; border-radius: 12px;
        padding: 20px 24px; animation: fadeUp .35s ease;
    }
    .result-safe   .r-title { color: #065F46; font-size: 1.05rem; font-weight: 700; }
    .result-danger .r-title { color: #991B1B; font-size: 1.05rem; font-weight: 700; }
    .result-safe   .r-body  { color: #047857; font-size: .85rem; margin-top: 6px; line-height: 1.6; }
    .result-danger .r-body  { color: #B91C1C; font-size: .85rem; margin-top: 6px; line-height: 1.6; }
    @keyframes fadeUp { from { opacity:0; transform:translateY(8px); } to { opacity:1; transform:translateY(0); } }

    /* ── Risk gauge ── */
    .gauge-wrap    { display:flex; flex-direction:column; align-items:center; gap:6px; padding:12px 0 8px; }
    .gauge-pct     { font-size:2.6rem; font-weight:800; line-height:1; }
    .gauge-lbl     { font-size:.76rem; font-weight:600; text-transform:uppercase; letter-spacing:.8px; color:#7C6F5E; }
    .gauge-track   { width:100%; height:10px; background:#F0EBE3; border-radius:99px; overflow:hidden; margin-top:6px; }
    .gauge-fill    { height:100%; border-radius:99px; transition:width .7s cubic-bezier(.4,0,.2,1); }

    /* ── Interp rows ── */
    .interp-row   { display:flex; gap:10px; align-items:flex-start; padding:9px 0; border-bottom:1px solid #F5F0E8; font-size:.84rem; color:#3D3530; }
    .interp-row:last-child { border-bottom:none; }
    .interp-dot   { width:7px; height:7px; border-radius:50%; background:#CC6B2C; margin-top:5px; flex-shrink:0; }

    /* ── Placeholder ── */
    .ph-wrap  { display:flex; flex-direction:column; align-items:center; gap:12px; padding:40px 20px; text-align:center; }
    .ph-icon  { font-size:2.6rem; }
    .ph-title { color:#1A1410; font-size:.95rem; font-weight:600; }
    .ph-body  { color:#7C6F5E; font-size:.84rem; line-height:1.7; max-width:260px; }

    /* ── Info rows ── */
    .info-row            { display:flex; justify-content:space-between; padding:8px 0; border-bottom:1px solid #F0EBE3; font-size:.83rem; }
    .info-row:last-child { border-bottom:none; }
    .info-key { color:#7C6F5E; }
    .info-val { color:#1A1410; font-weight:600; }

    /* ── Footer ── */
    .footer { text-align:center; font-size:.74rem; color:#B5A898; padding:20px 0 6px; border-top:1px solid #E5DDD2; margin-top:20px; line-height:1.9; }

    /* ── Misc ── */
    #MainMenu, footer { visibility:hidden; }
    h2,h3,h4 { color:#1A1410 !important; }
    hr        { border-color:#E5DDD2 !important; }
    .stAlert  { border-radius:10px !important; }
</style>
""", unsafe_allow_html=True)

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

def risk_color(prob: float):
    if prob < 0.30: return "#10B981", "#D1FAE5"   # hijau
    if prob < 0.60: return "#F59E0B", "#FEF3C7"   # kuning
    return "#EF4444", "#FEE2E2"                    # merah

# ── App Header ───────────────────────────────────────────────
st.markdown("""
<div class="app-header">
    <div class="icon-wrap">🧠</div>
    <div>
        <h1>Teen Mental Health Detector</h1>
        <p>Deteksi risiko depresi remaja berbasis pola penggunaan media sosial & indikator psikologis</p>
        <span class="badge">📊 Data Mining · Decision Tree Classifier</span>
    </div>
</div>
""", unsafe_allow_html=True)

if model is None:
    st.error("**Model tidak ditemukan.** Jalankan notebook `mental_health_classification.ipynb` "
             "(Restart & Run All) untuk menghasilkan `mental_health_model.sav`, lalu refresh halaman ini.")
    st.stop()

# ── SIDEBAR ──────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="padding:14px 16px 18px;">
        <div style="font-size:1rem;font-weight:700;color:#3D3530;">Input Data Remaja</div>
        <div style="font-size:.78rem;color:#9C8F7F;margin-top:3px;">
            Isi semua parameter, lalu klik Prediksi
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 👤 Identitas")
    age    = st.slider("Usia", 13, 19, 16, format="%d tahun")
    gender = st.radio("Jenis Kelamin", ["Laki-laki", "Perempuan"], horizontal=True)

    st.divider()
    st.markdown("### 📱 Kebiasaan Digital")
    daily_sm  = st.slider("Jam Medsos / Hari", 0.0, 8.0, 4.0, 0.1, format="%.1f jam")
    platform  = st.selectbox("Platform Utama", ["Instagram", "TikTok", "Keduanya (Both)"])
    screen_t  = st.slider("Screen Time Sebelum Tidur", 0.0, 3.0, 1.5, 0.1, format="%.1f jam")

    st.divider()
    st.markdown("### 🏃 Gaya Hidup")
    sleep_h  = st.slider("Durasi Tidur", 4.0, 9.0, 7.0, 0.1, format="%.1f jam")
    activity = st.slider("Aktivitas Fisik", 0.0, 2.0, 1.0, 0.1, format="%.1f jam/hari")
    social   = st.select_slider("Interaksi Sosial",
                                options=["Rendah", "Sedang", "Tinggi"], value="Sedang")

    st.divider()
    st.markdown("### 📚 Akademik & Mental")
    gpa       = st.slider("Nilai Akademik (GPA)", 2.0, 4.0, 3.0, 0.01, format="%.2f")
    stress    = st.slider("Tingkat Stres",    1, 10, 5, format="%d/10")
    anxiety   = st.slider("Tingkat Kecemasan", 1, 10, 5, format="%d/10")
    addiction = st.slider("Adiksi Medsos",    1, 10, 5, format="%d/10")

    st.divider()
    predict_btn = st.button("🔍 Analisis Sekarang", use_container_width=True, type="primary")

# ── MAIN LAYOUT ───────────────────────────────────────────────
col_l, col_r = st.columns([1, 1], gap="large")

# ── Kolom Kiri ────────────────────────────────────────────────
with col_l:
    # Ringkasan input
    rows = [
        ("Usia",                f"{age} tahun"),
        ("Jenis Kelamin",       gender),
        ("Jam Medsos / Hari",   f"{daily_sm:.1f} jam"),
        ("Platform",            platform),
        ("Durasi Tidur",        f"{sleep_h:.1f} jam"),
        ("Screen Sebelum Tidur", f"{screen_t:.1f} jam"),
        ("GPA",                  f"{gpa:.2f}"),
        ("Aktivitas Fisik",      f"{activity:.1f} jam/hari"),
        ("Interaksi Sosial",     social),
        ("Tingkat Stres",        f"{stress}/10"),
        ("Tingkat Kecemasan",    f"{anxiety}/10"),
        ("Adiksi Medsos",        f"{addiction}/10"),
    ]
    html_rows = "".join(
        f'<div class="param-row">'
        f'<span class="param-key">{k}</span>'
        f'<span class="param-val">{v}</span>'
        f'</div>'
        for k, v in rows
    )
    st.markdown(
        f'<div class="claude-card">'
        f'<div class="claude-card-title">📋 Ringkasan Parameter</div>'
        f'{html_rows}</div>',
        unsafe_allow_html=True
    )

    # Indikator cepat
    chips = []
    if stress >= 7:    chips.append(("🔴 Stres Tinggi",      "risk"))
    if anxiety >= 7:   chips.append(("🔴 Kecemasan Tinggi",  "risk"))
    if sleep_h < 6:    chips.append(("🟡 Kurang Tidur",      "warn"))
    if daily_sm >= 6:  chips.append(("🟡 Medsos Berlebih",   "warn"))
    if activity < 0.5: chips.append(("🟡 Kurang Aktif",      "warn"))
    if not chips:      chips.append(("🟢 Pola Hidup Baik",   "ok"))

    chips_html = "".join(
        f'<span class="chip {cls}">{label}</span>' for label, cls in chips
    )
    st.markdown(
        f'<div class="claude-card">'
        f'<div class="claude-card-title">⚡ Indikator Risiko Cepat</div>'
        f'<div style="padding:4px 0;">{chips_html}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

# ── Kolom Kanan ───────────────────────────────────────────────
with col_r:
    st.markdown('<div class="claude-card-title">🎯 Hasil Analisis</div>',
                unsafe_allow_html=True)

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
        fg, bg = risk_color(p_risk)

        # ── Result banner
        if pred == 0:
            st.markdown("""
            <div class="result-safe">
                <div class="r-title">✅ Tidak Terindikasi Depresi</div>
                <div class="r-body">
                    Berdasarkan data yang dimasukkan, remaja ini tidak menunjukkan
                    pola yang mengindikasikan risiko depresi secara signifikan.
                </div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="result-danger">
                <div class="r-title">⚠️ Terindikasi Risiko Depresi</div>
                <div class="r-body">
                    Pola data menunjukkan indikasi risiko depresi.
                    Sangat disarankan berkonsultasi dengan psikolog atau konselor.
                </div>
            </div>""", unsafe_allow_html=True)

        st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

        # ── Risk gauge
        st.markdown(f"""
        <div class="claude-card">
            <div class="claude-card-title">📈 Skor Risiko Depresi</div>
            <div class="gauge-wrap">
                <div class="gauge-pct" style="color:{fg};">{pct}%</div>
                <div class="gauge-lbl">Probabilitas Depresi</div>
                <div class="gauge-track">
                    <div class="gauge-fill" style="width:{pct}%;background:{fg};"></div>
                </div>
            </div>
        </div>""", unsafe_allow_html=True)

        # ── Dual metric
        m1, m2 = st.columns(2)
        with m1:
            st.metric("🟢 Probabilitas Normal",  f"{p_ok*100:.1f}%")
        with m2:
            d = "▲ Perlu Perhatian" if p_risk > 0.5 else "✓ Aman"
            st.metric("🔴 Probabilitas Depresi", f"{p_risk*100:.1f}%",
                      delta=d, delta_color="inverse")

        # ── Interpretasi
        notes = []
        if stress >= 7:    notes.append("Tingkat stres tinggi — faktor risiko utama depresi pada remaja.")
        if anxiety >= 7:   notes.append("Kecemasan tinggi berkorelasi langsung dengan risiko depresi.")
        if sleep_h < 6:    notes.append("Kurang tidur (<6 jam) memperburuk kondisi kesehatan mental.")
        if daily_sm >= 6:  notes.append("Penggunaan medsos berlebih (≥6 jam) dapat memperparah isolasi sosial.")
        if activity < 0.5: notes.append("Aktivitas fisik rendah berkaitan dengan risiko depresi lebih tinggi.")
        if not notes:       notes.append("Tidak ada faktor risiko dominan yang terdeteksi dari data ini.")

        items = "".join(
            f'<div class="interp-row">'
            f'<div class="interp-dot"></div>'
            f'<div>{n}</div></div>'
            for n in notes
        )
        st.markdown(
            f'<div class="claude-card">'
            f'<div class="claude-card-title">💡 Interpretasi Faktor Risiko</div>'
            f'{items}</div>',
            unsafe_allow_html=True
        )

    else:
        # ── Placeholder
        info_rows = [
            ("Algoritma",       "Decision Tree Classifier"),
            ("Training Data",   "1.200 data remaja (13–19 tahun)"),
            ("Fitur Input",     "12 atribut perilaku & psikologis"),
            ("Kelas Output",    "Depresi / Tidak Depresi"),
            ("Class Imbalance", "Ditangani dengan class_weight='balanced'"),
        ]
        info_html = "".join(
            f'<div class="info-row">'
            f'<span class="info-key">{k}</span>'
            f'<span class="info-val">{v}</span>'
            f'</div>'
            for k, v in info_rows
        )

        st.markdown(f"""
        <div class="claude-card">
            <div class="ph-wrap">
                <div class="ph-icon">🔬</div>
                <div class="ph-title">Siap Menganalisis</div>
                <div class="ph-body">
                    Lengkapi parameter di sidebar kiri, lalu klik
                    <strong>Analisis Sekarang</strong> untuk melihat hasil prediksi.
                </div>
            </div>
        </div>
        <div class="claude-card">
            <div class="claude-card-title">ℹ️ Tentang Model</div>
            {info_html}
        </div>""", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    Mini Project Data Mining &nbsp;·&nbsp; Decision Tree Classifier &nbsp;·&nbsp;
    Teen Mental Health Dataset (1.200 records)<br>
    ⚠️ <em>Hasil prediksi ini hanya untuk tujuan akademik, bukan diagnosis medis.
    Konsultasikan dengan profesional kesehatan mental untuk penilaian klinis.</em>
</div>
""", unsafe_allow_html=True)
