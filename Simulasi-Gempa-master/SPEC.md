# Simulasi Pergeseran Lempeng Tektonik & Kalkulasi Gempa

## 1. Deskripsi Project
Aplikasi web interaktif berbasis Python yang mensimulasikan fenomena pergeseran lempeng tektonik hingga terjadinya gempa bumi, menampilkan visualisasi propagasi gelombang seismik (P dan S), dan menghitung jarak hiposenter menggunakan data waktu tempuh. Project ini ditujukan untuk tugas mata kuliah Algoritma dan Pemrograman dengan fokus pada logika matematika, manipulasi state, dan visualisasi data.

## 2. Tech Stack
*   **Bahasa:** Python 3.10+
*   **GUI Framework:** Streamlit (Web-based, reactive)
*   **Visualisasi & Animasi:** Matplotlib (untuk gambar statis bertahap/step-by-step)
*   **Komputasi:** NumPy (untuk pembuatan array grafik)

## 3. Arsitektur Folder
```text
tectonic-simulator/
├── app.py                 # Entry point Streamlit (Layout & State Management)
├── core/
│   ├── __init__.py
│   ├── calculator.py      # Algoritma hitung jarak & validasi input
│   └── constants.py       # Konstanta kecepatan P & S berdasarkan material
├── visualization/
│   ├── __init__.py
│   ├── tectonic_plot.py   # Fungsi menggambar lempeng & gelombang (State 0-4)
│   └── graph_plot.py      # Fungsi menggambar grafik Delta-T vs Jarak
├── requirements.txt       # streamlit, matplotlib, numpy
└── SPEC.md                # Dokumen ini
```

## 4. Alur Algoritma Inti (Kalkulasi)
**Fungsi:** `hitung_jarak(tp, ts, vp, vs) -> float`
1. **Validasi 1:** Cek apakah $V_p > 0$, $V_s > 0$. Jika tidak, kembalikan error "Kecepatan harus positif".
2. **Validasi 2:** Cek apakah $V_p > V_s$. Jika tidak, kembalikan error "Vp harus lebih besar dari Vs".
3. **Validasi 3:** Cek apakah $t_s > t_p$. Jika tidak, kembalikan error "Waktu gelombang S harus lebih lambat dari P".
4. **Hitung Selisih Waktu:** $\Delta t = t_s - t_p$
5. **Hitung Denominator:** $denom = \frac{1}{V_s} - \frac{1}{V_p}$
6. **Hitung Jarak:** $d = \frac{\Delta t}{denom}$
7. **Return:** Nilai $d$ dibulatkan 2 desimal.

## 5. Alur Simulasi Visual (Animasi Step-by-Step)
*Karena Streamlit tidak mendukung animasi frame-by-frame yang mulus seperti game, simulasi akan menggunakan pendekatan **State Machine** yang berubah ketika user menekan tombol "Mulai Simulasi" hingga "Langkah Berikutnya".*

*   **State 0 (Idle):** Menampilkan gambar dua lempeng tektonik (segitiga/persegi panjang) yang berdampingan dengan stasiun seismik di kejauhan.
*   **State 1 (Pergeseran):** Gambar berubah, salah satu lempeng bergeser menabrak lempeng lain (tumpang tindih).
*   **State 2 (Gempa/Terjadinya Gelombang):** Muncul simbol bintang/gelembung di titik tumbukan (Episenter). Muncul lingkaran dalam (Gelombang P, warna Biru) dan lingkaran luar (Gelombang S, warna Merah).
*   **State 3 (Tiba di Stasiun):** Lingkaran biru menyentuh titik Stasiun (tP tercatat), kemudian lingkaran merah menyentuh titik Stasiun (tS tercatat).
*   **State 4 (Selesai):** Simulasi berhenti, form input diaktifkan untuk mengisi angka yang sesuai dengan simulasi, atau langsung menghitung berdasarkan skala simulasi.

## 6. Spesifikasi Grafik (Kurva Umum)
**Fungsi:** `buat_grafik_delta_t(vp, vs, max_detik)`
*   **Sumbu X ($\Delta t$):** Selisih waktu dari 0 hingga 50 detik (atau sesuai kebutuhan).
*   **Sumbu Y ($d$):** Jarak dalam kilometer.
*   **Kurva:** Menggunakan rumus yang diubah menjadi persamaan linear $y = mx$, yaitu $d = \Delta t \times \left( \frac{V_p \times V_s}{V_p - V_s} \right)$. Digambar sebagai garis lurus.
*   **Penanda (Marker):** Jika user sudah menghitung jarak, tambahkan titik merah besar pada grafik di koordinat ($\Delta t$ input, $d$ hasil) menggunakan `plt.scatter()`.

## 7. Spesifikasi UI/UX (Streamlit Layout)
*   **Sidebar (Kiri):**
    *   Dropdown preset material (Batu Sedimen, Batuan Beku, Mantel) -> otomatis mengisi $V_p$ dan $V_s$.
    *   Input Number: $V_p$, $V_s$ (bisa di-override manual).
    *   Input Number: $t_p$, $t_s$.
    *   Tombol "Hitung Jarak".
    *   Teks Hasil Kalkulasi (Jarak dalam km).
*   **Main Area (Kanan):**
    *   **Tab 1: Simulasi Lempeng:** Area gambar Matplotlib + Tombol "Jalankan Simulasi Bertahap".
    *   **Tab 2: Grafik Waktu vs Jarak:** Area gambar Matplotlib untuk kurva $\Delta t$ vs $d$.

## 8. Acceptance Criteria (Syarat Selesai)
- [ ] Program berjalan lokal via `streamlit run app.py`
- [ ] Tidak ada error ketika memasukkan input yang salah (muncul peringatan di layar).
- [ ] Rumus perhitungan menghasilkan nilai yang akurat (diverifikasi dengan kalkulator manual).
- [ ] Gambar lempeng berubah secara bertahap (minimal 3 tahap: diam -> bergeser -> gelombang menjalar).
- [ ] Grafik berhasil menampilkan garis lurus dan menandai titik hasil input user.
