# Flowchart Algoritma — Simulasi Gempa & Penentuan Hiposenter

## Flowchart Utama (Alur Program)

```mermaid
flowchart TD
    A([Mulai]) --> B["Input Data Parameter"]
    B --> B1["Pilih Jenis Material Batuan"]
    B1 --> B2["Set Kecepatan Gelombang P - Vp"]
    B2 --> B3["Set Kecepatan Gelombang S - Vs"]
    B3 --> B4{"Vp > Vs?"}
    B4 -->|Tidak| B2
    B4 -->|Ya| C["Input Waktu Tiba Gelombang 3 Stasiun"]
    C --> C1["Stasiun A: Input tP_A dan tS_A"]
    C1 --> C2["Stasiun B: Input tP_B dan tS_B"]
    C2 --> C3["Stasiun C: Input tP_C dan tS_C"]
    C3 --> D{"tS > tP untuk semua stasiun?"}
    D -->|Tidak| C
    D -->|Ya| E["Hitung Jarak Hiposenter per Stasiun"]

    E --> E1["Hitung delta_t = tS - tP"]
    E1 --> E2["Hitung pembagi = 1/Vs - 1/Vp"]
    E2 --> E3["Hitung jarak d = delta_t / pembagi"]
    E3 --> F["Dapatkan 3 radius: r1, r2, r3"]

    F --> G["Simulasi Lempeng Tektonik"]
    G --> G1["Tahap 0: Lempeng Diam"]
    G1 --> G2["Tahap 1: Lempeng Bergeser dan Bertumbukan"]
    G2 --> G3["Tahap 2: Gempa - Gelombang Seismik Muncul"]
    G3 --> G4["Tahap 3: Gelombang Tiba di Stasiun"]
    G4 --> G5["Tahap 4: Simulasi Selesai - tP dan tS Tercatat"]

    G5 --> H["Visualisasi Peta Atas - Trilateration"]
    H --> H1["Gambar 3 Stasiun pada Peta"]
    H1 --> H2["Hitung Radius Visual = Jarak Euclidean ke Hiposenter"]
    H2 --> H3["Gambar Lingkaran Radius Stasiun A"]
    H3 --> H4["Gambar Lingkaran Radius Stasiun B dan C"]
    H4 --> H5["Hitung Titik Perpotongan 3 Lingkaran"]

    H5 --> I["Trilateration - Hitung Hiposenter"]
    I --> I1["Bentuk Persamaan Lingkaran 3 Stasiun"]
    I1 --> I2["Linearisasi: Kurangi Pers 1 dari Pers 2 dan 3"]
    I2 --> I3["Selesaikan Sistem Linear 2x2"]
    I3 --> I4{"Determinan != 0?"}
    I4 -->|Tidak| I5["Error: Stasiun Segaris"]
    I5 --> C
    I4 -->|Ya| I6["Dapatkan Koordinat Hiposenter x, y"]

    I6 --> J["Tampilkan Hasil"]
    J --> J1["Koordinat Hiposenter"]
    J1 --> J2["Jarak per Stasiun"]
    J2 --> J3["Grafik delta_t vs Jarak"]
    J3 --> J4["Peta Lokasi Hiposenter dengan Lingkaran Berpotongan"]

    J4 --> K{Mulai Ulang?}
    K -->|Ya| A
    K -->|Tidak| L([Selesai])

    style A fill:#667eea,stroke:#4a5ad8,color:#fff
    style L fill:#00c9a7,stroke:#00a88a,color:#fff
    style I5 fill:#ff4444,stroke:#cc3333,color:#fff
    style B4 fill:#ffd93d,stroke:#ccad30,color:#333
    style D fill:#ffd93d,stroke:#ccad30,color:#333
    style I4 fill:#ffd93d,stroke:#ccad30,color:#333
    style K fill:#ffd93d,stroke:#ccad30,color:#333
    style I6 fill:#00c9a7,stroke:#00a88a,color:#fff
    style J1 fill:#6ee7b7,stroke:#4cc99a,color:#333
```

---

## Flowchart Perhitungan Jarak Hiposenter

```mermaid
flowchart TD
    A([Input: tP, tS, Vp, Vs]) --> B{"Vp > 0 dan Vs > 0?"}
    B -->|Tidak| E1["Error: Kecepatan harus positif"]
    B -->|Ya| C{"Vp > Vs?"}
    C -->|Tidak| E2["Error: Vp harus lebih besar dari Vs"]
    C -->|Ya| D{"tS > tP?"}
    D -->|Tidak| E3["Error: tS harus lebih lambat dari tP"]
    D -->|Ya| F["delta_t = tS - tP"]
    F --> G["pembagi = 1/Vs - 1/Vp"]
    G --> H["jarak = delta_t / pembagi"]
    H --> I(["Output: jarak dalam km"])

    style A fill:#667eea,stroke:#4a5ad8,color:#fff
    style I fill:#00c9a7,stroke:#00a88a,color:#fff
    style E1 fill:#ff4444,stroke:#cc3333,color:#fff
    style E2 fill:#ff4444,stroke:#cc3333,color:#fff
    style E3 fill:#ff4444,stroke:#cc3333,color:#fff
```

---

## Flowchart Trilateration (Penentuan Hiposenter)

```mermaid
flowchart TD
    A(["Input: 3 Stasiun x_i y_i dan 3 Radius r_i"]) --> B{"Jumlah stasiun = 3 dan radius = 3?"}
    B -->|Tidak| E1["Error: Diperlukan 3 stasiun dan 3 radius"]
    B -->|Ya| C{"Semua radius > 0?"}
    C -->|Tidak| E2["Error: Radius harus positif"]
    C -->|Ya| D["Bentuk Sistem Linear Ax = b"]

    D --> D1["Baris 1: 2*(x2-x1)*x + 2*(y2-y1)*y = r1^2 - r2^2 + x2^2 - x1^2 + y2^2 - y1^2"]
    D1 --> D2["Baris 2: 2*(x3-x1)*x + 2*(y3-y1)*y = r1^2 - r3^2 + x3^2 - x1^2 + y3^2 - y1^2"]

    D2 --> F{"det A != 0?"}
    F -->|Tidak| E3["Error: 3 stasiun segaris"]
    F -->|Ya| G["Selesaikan dengan Least Squares"]
    G --> H["hiposenter_x = hasil[0]"]
    H --> I["hiposenter_y = hasil[1]"]
    I --> J(["Output: Koordinat Hiposenter x, y"])

    style A fill:#667eea,stroke:#4a5ad8,color:#fff
    style J fill:#00c9a7,stroke:#00a88a,color:#fff
    style E1 fill:#ff4444,stroke:#cc3333,color:#fff
    style E2 fill:#ff4444,stroke:#cc3333,color:#fff
    style E3 fill:#ff4444,stroke:#cc3333,color:#fff
```

---

## Flowchart Radius Berpotongan (Visualisasi Peta Atas)

```mermaid
flowchart TD
    A(["Input: Posisi 3 Stasiun dan Koordinat Hiposenter"]) --> B{"Hiposenter diketahui?"}
    B -->|Ya| C["Hitung radius visual = jarak Euclidean tiap stasiun ke hiposenter"]
    B -->|Tidak| D["Gunakan radius asli dari perhitungan"]
    
    C --> E["r_vis_i = sqrt((x_stasiun_i - x_hipo)^2 + (y_stasiun_i - y_hipo)^2)"]
    D --> F["r_vis_i = radius_list_i"]
    
    E --> G["Gambar Lingkaran dari Setiap Stasiun"]
    F --> G
    
    G --> H["Hitung Titik Potong Antar Pasangan Lingkaran"]
    H --> H1["Pasangan A-B: Cari 2 titik potong"]
    H1 --> H2["Pasangan A-C: Cari 2 titik potong"]
    H2 --> H3["Pasangan B-C: Cari 2 titik potong"]
    H3 --> I["Gambar Penanda di Titik-Titik Perpotongan"]
    I --> J["Hiposenter berada di titik perpotongan ketiga lingkaran"]
    J --> K(["Output: Visualisasi Peta dengan Lingkaran Berpotongan"])

    style A fill:#667eea,stroke:#4a5ad8,color:#fff
    style K fill:#00c9a7,stroke:#00a88a,color:#fff
    style J fill:#6ee7b7,stroke:#4cc99a,color:#333
```

---

## Keterangan Simbol Flowchart

| Simbol | Arti |
|--------|------|
| Stadium (oval) | Mulai / Selesai |
| Persegi panjang | Proses / Aksi |
| Belah ketupat | Keputusan (Ya/Tidak) |
| Hijau | Proses berhasil / Output |
| Merah | Error / Kondisi gagal |
| Kuning | Titik keputusan |
| Biru | Input / Mulai |
