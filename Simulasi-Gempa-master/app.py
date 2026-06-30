"""
Simulasi Pergeseran Lempeng Tektonik & Kalkulasi Gempa
Entry point Streamlit — Layout & State Management.

Jalankan dengan:
    streamlit run app.py
"""

import streamlit as st
import matplotlib.pyplot as plt

from core.constants import PILIHAN_MATERIAL, DAFTAR_NAMA_MATERIAL
from core.calculator import hitung_jarak
from core.trilateration import hitung_trilateration
from core.history import muat_history, simpan_ke_history, hapus_history
from visualization.tectonic_plot import gambar_tahapan
from visualization.topdown_plot import gambar_peta_atas, STASIUN_DEFAULT
from visualization.graph_plot import buat_grafik_selisih_waktu


# Page Config
st.set_page_config(
    page_title="Simulasi Lempeng Tektonik",
    page_icon=None,
    layout="wide",
)

# Custom CSS
st.markdown(
    """
    <style>
    /* Import font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Dark theme base */
    .stApp {
        background: linear-gradient(160deg, #0a0a1a 0%, #0f1529 40%, #0d1117 100%);
        font-family: 'Inter', sans-serif;
    }
    .block-container {
        padding-top: 1.2rem;
        max-width: 960px;
    }
    h1, h2, h3 { color: #e8eaf6 !important; }

    /* Hide sidebar completely */
    section[data-testid="stSidebar"] { display: none; }

    /* Step Indicator */
    .step-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0;
        margin: 0.8rem auto 1.8rem auto;
        max-width: 620px;
    }
    .step-dot {
        width: 46px; height: 46px;
        border-radius: 50%;
        display: flex; align-items: center; justify-content: center;
        font-weight: 700; font-size: 16px;
        border: 2.5px solid #2a2d4a;
        color: #555;
        background: #14162a;
        transition: all 0.35s cubic-bezier(.4,0,.2,1);
        flex-shrink: 0;
        position: relative;
        z-index: 2;
    }
    .step-dot.active {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-color: #667eea;
        color: #fff;
        box-shadow: 0 0 22px rgba(102,126,234,0.45);
    }
    .step-dot.done {
        background: linear-gradient(135deg, #00c9a7 0%, #00b4d8 100%);
        border-color: #00c9a7;
        color: #fff;
        box-shadow: 0 0 14px rgba(0,201,167,0.3);
    }
    .step-line {
        height: 3px;
        flex: 1;
        background: #2a2d4a;
        transition: background 0.35s ease;
        z-index: 1;
    }
    .step-line.done {
        background: linear-gradient(90deg, #00c9a7, #667eea);
    }
    .step-label {
        text-align: center;
        font-size: 11px;
        color: #666;
        margin-top: 6px;
        font-weight: 500;
        transition: color 0.3s ease;
    }
    .step-label.active { color: #a5b4fc; font-weight: 600; }
    .step-label.done   { color: #6ee7b7; }
    .step-item {
        display: flex;
        flex-direction: column;
        align-items: center;
        min-width: 80px;
    }

    /* Card styling */
    .card {
        background: linear-gradient(145deg, #161b33 0%, #1a1f3a 100%);
        border: 1px solid #2a2f52;
        border-radius: 16px;
        padding: 28px 32px;
        margin-bottom: 1.2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.25);
        transition: border-color 0.3s ease;
    }
    .card:hover {
        border-color: #3d4580;
    }
    .card-title {
        font-size: 18px;
        font-weight: 700;
        color: #c9d1f5;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    /* Header hero */
    .hero-title {
        text-align: center;
        font-size: 28px;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #00d4ff 50%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-top: 2rem;
        margin-bottom: 4px;
        line-height: 1.3;
    }
    .hero-sub {
        text-align: center;
        font-size: 14px;
        color: #8888aa;
        margin-bottom: 1rem;
    }

    /* Button styling */
    .stButton > button {
        border-radius: 10px;
        font-weight: 600;
        font-family: 'Inter', sans-serif;
        padding: 0.55rem 1.5rem;
        transition: all 0.25s ease;
    }
    .stButton > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 18px rgba(102,126,234,0.35);
    }

    /* Result metric cards */
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #1a1f3a 0%, #1e2445 100%);
        border: 1px solid #333366;
        border-radius: 14px;
        padding: 16px 20px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.2);
    }
    div[data-testid="stMetric"] label {
        color: #8888bb !important;
        font-size: 12px !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: #e8eaf6 !important;
        font-weight: 700 !important;
        font-size: 1.2rem !important;
        overflow: none !important;
    }

    /* Success/Info boxes */
    .result-box {
        background: linear-gradient(135deg, #0d2818 0%, #1a3a2a 100%);
        border: 1px solid #2d6a4f;
        border-radius: 14px;
        padding: 20px 24px;
        text-align: center;
        margin: 1rem 0;
    }
    .result-value {
        font-size: 36px;
        font-weight: 800;
        background: linear-gradient(135deg, #40c057 0%, #00d4ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    .result-label {
        font-size: 13px;
        color: #6ee7b7;
        margin-top: 4px;
        font-weight: 500;
    }

    /* Divider */
    .subtle-divider {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #2a2f52, transparent);
        margin: 1.5rem 0;
    }

    /* History cards */
    .history-item {
        background: linear-gradient(145deg, #13162e 0%, #181d38 100%);
        border: 1px solid #252a4a;
        border-radius: 12px;
        padding: 14px 18px;
        margin-bottom: 8px;
        transition: all 0.25s ease;
        cursor: pointer;
    }
    .history-item:hover {
        border-color: #667eea;
        background: linear-gradient(145deg, #181d3a 0%, #1e2442 100%);
        box-shadow: 0 4px 16px rgba(102,126,234,0.15);
    }
    .history-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 6px;
    }
    .history-material {
        font-size: 14px;
        font-weight: 600;
        color: #a5b4fc;
    }
    .history-time {
        font-size: 11px;
        color: #555577;
    }
    .history-params {
        display: flex;
        gap: 16px;
        flex-wrap: wrap;
    }
    .history-param {
        font-size: 12px;
        color: #8888aa;
    }
    .history-param span {
        color: #c9d1f5;
        font-weight: 600;
    }
    .history-result {
        margin-top: 6px;
        font-size: 13px;
        color: #6ee7b7;
        font-weight: 600;
    }
    .history-section-title {
        font-size: 15px;
        font-weight: 600;
        color: #8888bb;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .history-empty {
        text-align: center;
        color: #555577;
        font-size: 13px;
        padding: 20px;
        font-style: italic;
    }

    /* Station card styling */
    .station-card {
        background: linear-gradient(145deg, #161b33 0%, #1a1f3a 100%);
        border: 1px solid #2a2f52;
        border-radius: 12px;
        padding: 16px 20px;
        margin-bottom: 0.8rem;
    }
    .station-card-a { border-left: 3px solid #00d4ff; }
    .station-card-b { border-left: 3px solid #ff6b6b; }
    .station-card-c { border-left: 3px solid #ffd93d; }
    .station-name {
        font-size: 15px;
        font-weight: 700;
        margin-bottom: 8px;
    }
    .station-name-a { color: #00d4ff; }
    .station-name-b { color: #ff6b6b; }
    .station-name-c { color: #ffd93d; }

    /* Footer */
    .footer-text {
        text-align: center;
        color: #444466;
        font-size: 12px;
        margin-top: 2rem;
        padding-bottom: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# Session State Init
if "langkah_saat_ini" not in st.session_state:
    st.session_state.langkah_saat_ini = 1

if "tahapan_simulasi" not in st.session_state:
    st.session_state.tahapan_simulasi = 0

if "tahapan_peta_atas" not in st.session_state:
    st.session_state.tahapan_peta_atas = 0

if "hasil_jarak" not in st.session_state:
    st.session_state.hasil_jarak = None

if "hasil_selisih_waktu" not in st.session_state:
    st.session_state.hasil_selisih_waktu = None

if "kalkulasi_error" not in st.session_state:
    st.session_state.kalkulasi_error = None

# Data 3 stasiun
if "hasil_3_stasiun" not in st.session_state:
    st.session_state.hasil_3_stasiun = None  # list of 3 dicts

if "hasil_trilateration" not in st.session_state:
    st.session_state.hasil_trilateration = None  # dict from trilateration

# Muat data terakhir dari history sebagai default (local storage persistence)
history_data = muat_history()
last_entry = history_data[0] if history_data else None

# Simpan input di session state agar tidak hilang saat pindah step
if "input_material" not in st.session_state:
    st.session_state.input_material = last_entry["material"] if last_entry else DAFTAR_NAMA_MATERIAL[0]

if "input_kec_p" not in st.session_state:
    st.session_state.input_kec_p = last_entry["kec_p"] if last_entry else PILIHAN_MATERIAL[DAFTAR_NAMA_MATERIAL[0]]["kec_p"]

if "input_kec_s" not in st.session_state:
    st.session_state.input_kec_s = last_entry["kec_s"] if last_entry else PILIHAN_MATERIAL[DAFTAR_NAMA_MATERIAL[0]]["kec_s"]

# Input waktu untuk 3 stasiun
for i, nama in enumerate(["A", "B", "C"]):
    key_tp = f"input_waktu_p_{nama}"
    key_ts = f"input_waktu_s_{nama}"
    if key_tp not in st.session_state:
        # Default waktu berbeda per stasiun untuk demo
        defaults_tp = [5.0, 8.0, 6.5]
        defaults_ts = [12.0, 18.0, 14.5]
        st.session_state[key_tp] = defaults_tp[i]
        st.session_state[key_ts] = defaults_ts[i]


# Helper: Navigation
def ke_langkah(langkah):
    """Pindah ke langkah tertentu."""
    st.session_state.langkah_saat_ini = langkah


def mulai_ulang():
    """Reset semua state ke awal."""
    st.session_state.langkah_saat_ini = 1
    st.session_state.tahapan_simulasi = 0
    st.session_state.tahapan_peta_atas = 0
    st.session_state.hasil_jarak = None
    st.session_state.hasil_selisih_waktu = None
    st.session_state.kalkulasi_error = None
    st.session_state.hasil_3_stasiun = None
    st.session_state.hasil_trilateration = None


# HEADER
st.markdown('<div class="hero-title">Simulasi Lempeng Tektonik & Kalkulasi Gempa</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Simulasi interaktif pergeseran lempeng, propagasi gelombang seismik, dan penentuan lokasi hiposenter dengan 3 stasiun (trilateration)</div>', unsafe_allow_html=True)


# STEP INDICATOR
langkah = st.session_state.langkah_saat_ini

step_names = ["Input Data", "Simulasi", "Hasil"]
step_icons = ["1", "2", "3"]

# Build step indicator HTML
indicator_html = '<div class="step-container">'
for i in range(3):
    step_num = i + 1
    if step_num < langkah:
        dot_class = "done"
        label_class = "done"
        icon = "OK"
    elif step_num == langkah:
        dot_class = "active"
        label_class = "active"
        icon = step_icons[i]
    else:
        dot_class = ""
        label_class = ""
        icon = str(step_num)

    indicator_html += f'''
        <div class="step-item">
            <div class="step-dot {dot_class}">{icon}</div>
            <div class="step-label {label_class}">{step_names[i]}</div>
        </div>
    '''
    if i < 2:
        line_class = "done" if step_num < langkah else ""
        indicator_html += f'<div class="step-line {line_class}"></div>'

indicator_html += '</div>'
st.markdown(indicator_html, unsafe_allow_html=True)
st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════
#  STEP 1 — INPUT DATA
# ═══════════════════════════════════════════════════════════════
if langkah == 1:

    st.markdown("### Langkah 1 — Masukkan Data Parameter")
    st.markdown(
        "Pilih jenis material batuan dan masukkan parameter gelombang seismik "
        "untuk **3 stasiun** (A, B, C). Data ini digunakan untuk menghitung "
        "jarak hiposenter dari masing-masing stasiun melalui **trilateration**."
    )

    # Card: Jenis Material
    st.markdown('<div class="card"><div class="card-title">Jenis Material Batuan</div></div>', unsafe_allow_html=True)

    def on_material_change():
        mat = st.session_state.sel_material
        st.session_state.input_material = mat
        st.session_state.input_kec_p = PILIHAN_MATERIAL[mat]["kec_p"]
        st.session_state.input_kec_s = PILIHAN_MATERIAL[mat]["kec_s"]

    material = st.selectbox(
        "Pilih preset material",
        DAFTAR_NAMA_MATERIAL,
        index=DAFTAR_NAMA_MATERIAL.index(st.session_state.input_material),
        help="Memilih material akan mengisi Vp dan Vs secara otomatis.",
        key="sel_material",
        on_change=on_material_change
    )

    pilihan = PILIHAN_MATERIAL[material]
    st.caption(f"{pilihan['deskripsi']}")

    st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

    # Card: Kecepatan Gelombang
    st.markdown('<div class="card"><div class="card-title">Kecepatan Gelombang</div></div>', unsafe_allow_html=True)

    kol_v1, kol_v2 = st.columns(2)
    with kol_v1:
        kec_p = st.number_input(
            "Vp — Gelombang P (km/s)",
            min_value=0.1,
            value=st.session_state.input_kec_p,
            step=0.1,
            format="%.2f",
            key="inp_kec_p",
            help="Kecepatan gelombang primer (P-wave). Biasanya lebih cepat dari Vs.",
        )
    with kol_v2:
        kec_s = st.number_input(
            "Vs — Gelombang S (km/s)",
            min_value=0.1,
            value=st.session_state.input_kec_s,
            step=0.1,
            format="%.2f",
            key="inp_kec_s",
            help="Kecepatan gelombang sekunder (S-wave). Biasanya lebih lambat dari Vp.",
        )

    # Validasi visual
    if kec_p <= kec_s:
        st.warning("Vp harus lebih besar dari Vs. Periksa kembali nilai kecepatan.")

    st.session_state.input_kec_p = kec_p
    st.session_state.input_kec_s = kec_s

    st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

    # ═══ Card: Waktu Tiba Gelombang — 3 Stasiun ═══
    st.markdown('<div class="card"><div class="card-title">Waktu Tiba Gelombang — 3 Stasiun Seismik</div></div>', unsafe_allow_html=True)
    st.markdown(
        "Masukkan waktu tiba gelombang P (tP) dan S (tS) yang tercatat "
        "di masing-masing stasiun seismik."
    )

    nama_stasiun = ["A", "B", "C"]
    warna_stasiun = {"A": "#00d4ff", "B": "#ff6b6b", "C": "#ffd93d"}
    kelas_stasiun = {"A": "a", "B": "b", "C": "c"}

    for nama in nama_stasiun:
        kls = kelas_stasiun[nama]
        warna = warna_stasiun[nama]
        pos_info = STASIUN_DEFAULT[nama_stasiun.index(nama)]

        st.markdown(
            f'<div class="station-card station-card-{kls}">'
            f'<div class="station-name station-name-{kls}">△ Stasiun {nama} '
            f'<span style="font-size:11px;font-weight:400;color:#8888aa;">'
            f'(Posisi: {pos_info["x"]}, {pos_info["y"]})</span></div></div>',
            unsafe_allow_html=True,
        )

        kol_tp, kol_ts = st.columns(2)
        with kol_tp:
            tp_val = st.number_input(
                f"tP — Stasiun {nama} (detik)",
                min_value=0.0,
                value=st.session_state[f"input_waktu_p_{nama}"],
                step=0.5,
                format="%.2f",
                key=f"inp_waktu_p_{nama}",
                help=f"Waktu tiba gelombang P di Stasiun {nama}.",
            )
        with kol_ts:
            ts_val = st.number_input(
                f"tS — Stasiun {nama} (detik)",
                min_value=0.0,
                value=st.session_state[f"input_waktu_s_{nama}"],
                step=0.5,
                format="%.2f",
                key=f"inp_waktu_s_{nama}",
                help=f"Waktu tiba gelombang S di Stasiun {nama}. Harus > tP.",
            )

        # Validasi per stasiun
        if ts_val <= tp_val:
            st.warning(f"Stasiun {nama}: tS harus lebih besar dari tP.")

        st.session_state[f"input_waktu_p_{nama}"] = tp_val
        st.session_state[f"input_waktu_s_{nama}"] = ts_val

    st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

    # Ringkasan parameter
    st.markdown("#### Ringkasan Parameter")

    # Kecepatan
    kol_r1, kol_r2 = st.columns(2)
    kol_r1.metric("Vp", f"{kec_p} km/s")
    kol_r2.metric("Vs", f"{kec_s} km/s")

    # Waktu per stasiun
    kol_s1, kol_s2, kol_s3 = st.columns(3)
    for kol, nama in zip([kol_s1, kol_s2, kol_s3], nama_stasiun):
        tp_v = st.session_state[f"input_waktu_p_{nama}"]
        ts_v = st.session_state[f"input_waktu_s_{nama}"]
        kol.metric(f"Stasiun {nama}", f"tP={tp_v}s | tS={ts_v}s")

    st.markdown("")

    # Tombol Lanjut
    kol_spacer, kol_btn = st.columns([3, 1])
    with kol_btn:
        if st.button("Lanjut ke Simulasi  ->", use_container_width=True, type="primary"):
            # Hitung jarak untuk setiap stasiun
            hasil_list = []
            ada_error = False
            error_msg = ""

            for i, nama in enumerate(nama_stasiun):
                tp_v = st.session_state[f"input_waktu_p_{nama}"]
                ts_v = st.session_state[f"input_waktu_s_{nama}"]
                hasil = hitung_jarak(tp_v, ts_v, kec_p, kec_s)

                if hasil["berhasil"]:
                    hasil_list.append({
                        "stasiun": nama,
                        "waktu_p": tp_v,
                        "waktu_s": ts_v,
                        "jarak": hasil["jarak"],
                        "selisih_waktu": hasil["selisih_waktu"],
                    })
                else:
                    ada_error = True
                    error_msg = f"Stasiun {nama}: {hasil['kesalahan']}"
                    break

            if not ada_error and len(hasil_list) == 3:
                st.session_state.hasil_3_stasiun = hasil_list

                # Jarak pertama untuk backward compatibility
                st.session_state.hasil_jarak = hasil_list[0]["jarak"]
                st.session_state.hasil_selisih_waktu = hasil_list[0]["selisih_waktu"]
                st.session_state.kalkulasi_error = None

                # Hitung trilateration
                stasiun_data = [
                    {"x": STASIUN_DEFAULT[i]["x"],
                     "y": STASIUN_DEFAULT[i]["y"],
                     "nama": STASIUN_DEFAULT[i]["nama"]}
                    for i in range(3)
                ]
                radius_data = [h["jarak"] for h in hasil_list]

                trilat = hitung_trilateration(stasiun_data, radius_data)
                st.session_state.hasil_trilateration = trilat

                # Simpan ke history (stasiun A sebagai data utama)
                simpan_ke_history(
                    material=material,
                    kec_p=kec_p,
                    kec_s=kec_s,
                    waktu_p=hasil_list[0]["waktu_p"],
                    waktu_s=hasil_list[0]["waktu_s"],
                    hasil_jarak=hasil_list[0]["jarak"],
                    selisih_waktu=hasil_list[0]["selisih_waktu"],
                )
            else:
                st.session_state.hasil_3_stasiun = None
                st.session_state.hasil_jarak = None
                st.session_state.hasil_selisih_waktu = None
                st.session_state.hasil_trilateration = None
                st.session_state.kalkulasi_error = error_msg

            ke_langkah(2)
            st.rerun()

    st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════
#  STEP 2 — SIMULASI LEMPENG
# ═══════════════════════════════════════════════════════════════
elif langkah == 2:

    st.markdown("### Langkah 2 — Simulasi Pergeseran Lempeng")
    st.markdown(
        "Jalankan simulasi bertahap untuk melihat proses pergeseran lempeng tektonik, "
        "terjadinya gempa, dan propagasi gelombang seismik."
    )

    # Tampilkan error kalkulasi jika ada
    if st.session_state.kalkulasi_error:
        st.error(f"Error pada data input: **{st.session_state.kalkulasi_error}**. "
                 "Kembali ke Step 1 untuk memperbaiki.")

    # ═══ TAB: Simulasi Samping & Peta Atas ═══
    tab_samping, tab_atas = st.tabs(["🔬 Simulasi Samping (Lempeng)", "🗺️ Peta Atas (Trilateration)"])

    # ────── TAB 1: Simulasi Samping ──────
    with tab_samping:
        # Status simulasi
        label_tahapan = {
            0: "Tahapan 0 — Diam (Idle)",
            1: "Tahapan 1 — Lempeng bergeser & bertumbukan",
            2: "Tahapan 2 — Gempa! Gelombang seismik muncul",
            3: "Tahapan 3 — Gelombang tiba di stasiun",
            4: "Tahapan 4 — Simulasi selesai",
        }

        st.info(f"**Status:** {label_tahapan[st.session_state.tahapan_simulasi]}")

        # Tombol kontrol simulasi
        kol_t1, kol_t2, kol_t3 = st.columns(3)

        with kol_t1:
            if st.session_state.tahapan_simulasi == 0:
                if st.button("Mulai Simulasi", use_container_width=True, type="primary"):
                    st.session_state.tahapan_simulasi = 1
                    st.rerun()
            else:
                if st.session_state.tahapan_simulasi < 4:
                    if st.button("Langkah Berikutnya", use_container_width=True, type="primary"):
                        st.session_state.tahapan_simulasi += 1
                        st.rerun()

        with kol_t2:
            if st.session_state.tahapan_simulasi > 0:
                if st.button("Langkah Sebelumnya", use_container_width=True):
                    st.session_state.tahapan_simulasi -= 1
                    st.rerun()

        with kol_t3:
            if st.session_state.tahapan_simulasi > 0:
                if st.button("Reset Simulasi", use_container_width=True):
                    st.session_state.tahapan_simulasi = 0
                    st.rerun()

        # Gambar simulasi
        gambar_sim = gambar_tahapan(st.session_state.tahapan_simulasi)
        st.pyplot(gambar_sim)
        plt.close(gambar_sim)

        # Deskripsi tahapan
        deskripsi_tahapan = {
            0: "Dua lempeng tektonik dalam keadaan diam berdampingan. "
               "Stasiun seismik berada di kejauhan. Tekan **Mulai Simulasi** untuk memulai.",
            1: "Lempeng A (oseanik) bergerak menuju Lempeng B (kontinental) "
               "dan mulai bertumbukan (subduksi).",
            2: "Tumbukan menghasilkan gempa! Gelombang P (biru, lebih cepat) "
               "dan Gelombang S (merah, lebih lambat) mulai menjalar dari hiposenter.",
            3: "Gelombang P yang lebih cepat telah tiba di stasiun seismik (tP tercatat). "
               "Gelombang S masih dalam perjalanan.",
            4: "Kedua gelombang telah tiba. Waktu tP dan tS tercatat. "
               "Buka tab **Peta Atas** untuk melihat trilateration!",
        }
        st.caption(deskripsi_tahapan[st.session_state.tahapan_simulasi])

    # ────── TAB 2: Peta Atas (Trilateration) ──────
    with tab_atas:
        label_tahapan_atas = {
            0: "Tahapan 0 — 3 Stasiun siap mengukur",
            1: "Tahapan 1 — Lingkaran radius Stasiun A",
            2: "Tahapan 2 — Semua lingkaran radius (Trilateration)",
            3: "Tahapan 3 — Hiposenter teridentifikasi!",
        }

        st.info(f"**Status Peta Atas:** {label_tahapan_atas[st.session_state.tahapan_peta_atas]}")

        # Tombol kontrol peta atas
        kol_pa1, kol_pa2, kol_pa3 = st.columns(3)

        with kol_pa1:
            if st.session_state.tahapan_peta_atas == 0:
                if st.button("Mulai Trilateration", use_container_width=True, type="primary", key="btn_mulai_peta"):
                    st.session_state.tahapan_peta_atas = 1
                    st.rerun()
            else:
                if st.session_state.tahapan_peta_atas < 3:
                    if st.button("Tahap Berikutnya", use_container_width=True, type="primary", key="btn_next_peta"):
                        st.session_state.tahapan_peta_atas += 1
                        st.rerun()

        with kol_pa2:
            if st.session_state.tahapan_peta_atas > 0:
                if st.button("Tahap Sebelumnya", use_container_width=True, key="btn_prev_peta"):
                    st.session_state.tahapan_peta_atas -= 1
                    st.rerun()

        with kol_pa3:
            if st.session_state.tahapan_peta_atas > 0:
                if st.button("Reset Peta", use_container_width=True, key="btn_reset_peta"):
                    st.session_state.tahapan_peta_atas = 0
                    st.rerun()

        # Siapkan data radius
        radius_list = None
        if st.session_state.hasil_3_stasiun:
            radius_list = [h["jarak"] for h in st.session_state.hasil_3_stasiun]

        # Gambar peta atas
        gambar_atas = gambar_peta_atas(
            tahapan=st.session_state.tahapan_peta_atas,
            radius_list=radius_list,
            hiposenter=st.session_state.hasil_trilateration,
        )
        st.pyplot(gambar_atas)
        plt.close(gambar_atas)

        # Deskripsi tahapan peta
        deskripsi_peta = {
            0: "Tiga stasiun seismik (A, B, C) ditempatkan pada peta. "
               "Tekan **Mulai Trilateration** untuk melihat proses penentuan hiposenter.",
            1: "Lingkaran radius dari **Stasiun A** menunjukkan jarak ke hiposenter "
               "berdasarkan selisih waktu tP dan tS.",
            2: "Semua lingkaran radius ditampilkan. Perpotongan 3 lingkaran "
               "menentukan lokasi hiposenter (trilateration).",
            3: "**Hiposenter ditemukan!** Titik perpotongan 3 lingkaran menandai "
               "lokasi pusat gempa.",
        }
        st.caption(deskripsi_peta[st.session_state.tahapan_peta_atas])

        # Info jarak per stasiun
        if st.session_state.hasil_3_stasiun and st.session_state.tahapan_peta_atas >= 2:
            st.markdown("##### Jarak Hiposenter per Stasiun")
            kol_s1, kol_s2, kol_s3 = st.columns(3)
            for kol, h in zip([kol_s1, kol_s2, kol_s3], st.session_state.hasil_3_stasiun):
                kol.metric(f"Stasiun {h['stasiun']}", f"{h['jarak']} km")

    st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

    # Navigasi step
    kol_back, kol_spacer, kol_next = st.columns([1, 2, 1])

    with kol_back:
        if st.button("<-  Kembali ke Input", use_container_width=True):
            ke_langkah(1)
            st.rerun()

    with kol_next:
        tombol_aktif = (st.session_state.tahapan_simulasi >= 4 or
                        st.session_state.tahapan_peta_atas >= 3)
        if tombol_aktif:
            if st.button("Lihat Hasil  ->", use_container_width=True, type="primary"):
                ke_langkah(3)
                st.rerun()
        else:
            st.button(
                "Lihat Hasil  ->",
                use_container_width=True,
                disabled=True,
                help="Selesaikan simulasi samping (Tahapan 4) atau peta atas (Tahapan 3) terlebih dahulu.",
            )


# ═══════════════════════════════════════════════════════════════
#  STEP 3 — HASIL & GRAFIK
# ═══════════════════════════════════════════════════════════════
elif langkah == 3:

    st.markdown("### Langkah 3 — Hasil Kalkulasi & Lokasi Hiposenter")

    kec_p = st.session_state.input_kec_p
    kec_s = st.session_state.input_kec_s

    # Tampilkan error atau hasil
    if st.session_state.kalkulasi_error:
        st.error(f"⚠️ {st.session_state.kalkulasi_error}")
        st.markdown("Kembali ke **Step 1** untuk memperbaiki data input.")
    else:
        # ═══ Hasil Trilateration (Hiposenter) ═══
        trilat = st.session_state.hasil_trilateration
        if trilat and trilat.get("berhasil"):
            st.markdown(
                f"""
                <div class="result-box">
                    <div class="result-label">LOKASI HIPOSENTER (Trilateration)</div>
                    <div class="result-value">({trilat['x']}, {trilat['y']})</div>
                    <div class="result-label">Koordinat titik pusat gempa dari perpotongan 3 lingkaran</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        elif trilat:
            st.warning(f"Trilateration gagal: {trilat.get('kesalahan', 'Unknown error')}")

        st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

        # ═══ Jarak per Stasiun ═══
        st.markdown("#### Jarak Hiposenter per Stasiun")

        if st.session_state.hasil_3_stasiun:
            kol_s1, kol_s2, kol_s3 = st.columns(3)
            for kol, h in zip([kol_s1, kol_s2, kol_s3], st.session_state.hasil_3_stasiun):
                kol.metric(
                    f"Stasiun {h['stasiun']}",
                    f"{h['jarak']} km",
                    delta=f"Δt = {h['selisih_waktu']} s",
                )

        st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

        # ═══ Ringkasan Parameter ═══
        st.markdown("#### Parameter yang Digunakan")
        kol_m1, kol_m2 = st.columns(2)
        kol_m1.metric("Vp", f"{kec_p} km/s")
        kol_m2.metric("Vs", f"{kec_s} km/s")

        st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

        # ═══ Detail Perhitungan per Stasiun ═══
        with st.expander("Detail Perhitungan per Stasiun", expanded=True):
            if st.session_state.hasil_3_stasiun:
                for h in st.session_state.hasil_3_stasiun:
                    st.markdown(f"**Stasiun {h['stasiun']}:**")
                    pembagi = (1.0 / kec_s) - (1.0 / kec_p)
                    st.latex(
                        r"\Delta t_{" + h['stasiun'] + r"} = t_s - t_p = "
                        + f"{h['waktu_s']} - {h['waktu_p']} = {h['selisih_waktu']}"
                        + r"\text{ detik}"
                    )
                    st.latex(
                        r"d_{" + h['stasiun'] + r"} = \frac{\Delta t}{"
                        r"\frac{1}{V_s} - \frac{1}{V_p}} = "
                        + f"{h['jarak']}"
                        + r"\text{ km}"
                    )
                    st.markdown("---")

            # Rumus trilateration
            if trilat and trilat.get("berhasil"):
                st.markdown("**Trilateration — Lokasi Hiposenter:**")
                st.latex(
                    r"(x - x_i)^2 + (y - y_i)^2 = r_i^2 \quad (i = 1,2,3)"
                )
                st.markdown(
                    "Tiga persamaan lingkaran dilinearisasi dan diselesaikan "
                    "untuk mendapatkan koordinat hiposenter."
                )
                st.latex(
                    r"\text{Hiposenter} = (" + f"{trilat['x']}, {trilat['y']}" + r")"
                )

        st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

        # ═══ Peta Atas Hasil Final ═══
        st.markdown("#### Peta Lokasi Hiposenter")
        if st.session_state.hasil_3_stasiun:
            radius_list = [h["jarak"] for h in st.session_state.hasil_3_stasiun]
            gambar_atas_final = gambar_peta_atas(
                tahapan=3,
                radius_list=radius_list,
                hiposenter=trilat,
            )
            st.pyplot(gambar_atas_final)
            plt.close(gambar_atas_final)

        st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

        # ═══ Grafik Δt vs Jarak (Stasiun A sebagai referensi) ═══
        st.markdown("#### Grafik Δt vs Jarak Hiposenter")
        st.markdown(
            "Grafik menunjukkan hubungan antara selisih waktu tiba "
            "gelombang P dan S terhadap jarak hiposenter."
        )

        selisih_waktu_maks = st.slider(
            "Batas maksimum Δt (detik)",
            min_value=10.0,
            max_value=200.0,
            value=50.0,
            step=5.0,
        )

        # Gunakan data stasiun A sebagai referensi untuk grafik
        dt_ref = st.session_state.hasil_3_stasiun[0]["selisih_waktu"] if st.session_state.hasil_3_stasiun else None
        d_ref = st.session_state.hasil_3_stasiun[0]["jarak"] if st.session_state.hasil_3_stasiun else None

        gambar_grafik = buat_grafik_selisih_waktu(
            kec_p=kec_p,
            kec_s=kec_s,
            detik_maks=selisih_waktu_maks,
            masukan_selisih_waktu=dt_ref,
            hasil_jarak=d_ref,
        )
        st.pyplot(gambar_grafik)
        plt.close(gambar_grafik)

        # Rumus
        with st.expander("Rumus yang Digunakan"):
            st.latex(r"d = \Delta t \times \frac{V_p \times V_s}{V_p - V_s}")
            st.markdown(
                "Di mana:\n"
                "- **d** = jarak hiposenter (km)\n"
                "- **Δt** = selisih waktu tiba gelombang P dan S (detik)\n"
                "- **Vp** = kecepatan gelombang P (km/s)\n"
                "- **Vs** = kecepatan gelombang S (km/s)"
            )

    st.markdown('<hr class="subtle-divider">', unsafe_allow_html=True)

    # Navigasi step
    kol_back, kol_spacer, kol_restart = st.columns([1, 2, 1])

    with kol_back:
        if st.button("<-  Kembali ke Simulasi", use_container_width=True):
            ke_langkah(2)
            st.rerun()

    with kol_restart:
        if st.button("Mulai Ulang", use_container_width=True, type="primary"):
            mulai_ulang()
            st.rerun()


# Footer
st.markdown(
    '<div class="footer-text">'
    "Simulasi Pergeseran Lempeng Tektonik & Kalkulasi Gempa "
    "— Tugas Mata Kuliah Algoritma dan Pemrograman"
    "</div>",
    unsafe_allow_html=True,
)
