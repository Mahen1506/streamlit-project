# Simulasi Pergeseran Lempeng Tektonik & Kalkulasi Gempa

Aplikasi web interaktif berbasis Python untuk mensimulasikan fenomena pergeseran lempeng tektonik, visualisasi propagasi gelombang seismik (P dan S), dan perhitungan jarak hiposenter gempa.

## 🚀 Fitur Utama

- **Simulasi Lempeng Bertahap**: Visualisasi step-by-step dari kondisi diam hingga gelombang tiba di stasiun.
- **Kalkulasi Akurat**: Menghitung jarak hiposenter menggunakan selisih waktu tiba gelombang P dan S.
- **Grafik Interaktif**: Visualisasi hubungan linear $\Delta t$ terhadap Jarak.
- **Preset Material**: Pilihan cepat untuk Batuan Sedimen, Batuan Beku, dan Mantel.

---

## 🛠️ Persyaratan Sistem

- **Python**: Versi 3.10 atau lebih baru.
- **Sistem Operasi**: Windows, macOS, atau Linux.

---

## 📦 Instalasi & Setup

### 1. Persiapkan Lingkungan (Opsional tapi Direkomendasikan)
Buat virtual environment agar dependensi tidak bentrok dengan project lain:

```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. Instal Dependensi
Instal pustaka yang dibutuhkan menggunakan pip:

```bash
pip install -r requirements.txt
```
*Jika `pip` tidak ditemukan, gunakan `python -m pip install -r requirements.txt`.*

---

## 🏃 Cara Menjalankan

Jalankan aplikasi menggunakan perintah Streamlit:

```bash
streamlit run app.py
```

Setelah dijalankan, buka browser dan akses alamat yang muncul (biasanya `http://localhost:8501`).

---

## 📁 Struktur Folder

```text
tectonic-simulator/
├── app.py                 # Entry point (Layout & Logic)
├── core/
│   ├── calculator.py      # Algoritma hitung jarak
│   └── constants.py       # Preset material & kecepatan
├── visualization/
│   ├── tectonic_plot.py   # Visualisasi lempeng (State 0-4)
│   └── graph_plot.py      # Grafik Delta-T vs Jarak
├── requirements.txt       # Daftar dependensi
└── README.md              # Panduan ini
```

---

## 📐 Rumus yang Digunakan

Jarak hiposenter ($d$) dihitung berdasarkan selisih waktu tiba gelombang S ($t_s$) dan P ($t_p$):

$$d = \frac{t_s - t_p}{\frac{1}{V_s} - \frac{1}{V_p}}$$

Atau:
$$d = \Delta t \times \left( \frac{V_p \times V_s}{V_p - V_s} \right)$$

---
*Project ini dibuat untuk tugas mata kuliah Algoritma dan Pemrograman.*
