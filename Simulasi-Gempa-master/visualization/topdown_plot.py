"""
Visualisasi peta tampak atas (top-down / bird's eye view)
dengan 3 stasiun seismik dan lingkaran radius untuk trilateration
menentukan lokasi hiposenter gempa.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


# Posisi default 3 stasiun (dalam koordinat peta relatif)
STASIUN_DEFAULT = [
    {"nama": "A", "x": -70, "y": 45, "warna": "#00d4ff"},
    {"nama": "B", "x": 30, "y": 35, "warna": "#ff6b6b"},
    {"nama": "C", "x": -50, "y": -15, "warna": "#ffd93d"},
]

# Warna lingkaran radius per stasiun
WARNA_LINGKARAN = ["#00d4ff", "#ff6b6b", "#ffd93d"]


def _gambar_grid_peta(sumbu):
    """Gambar grid koordinat ala peta (latitude/longitude style)."""
    sumbu.set_xlim(-180, 180)
    sumbu.set_ylim(-70, 80)
    sumbu.set_aspect("equal")
    sumbu.set_facecolor("#0d1117")

    # Grid garis
    for lon in range(-180, 181, 30):
        alpha = 0.3 if lon % 60 == 0 else 0.1
        sumbu.axvline(x=lon, color="#2a3a4a", linewidth=0.5, alpha=alpha, zorder=1)
    for lat in range(-60, 81, 15):
        alpha = 0.3 if lat % 30 == 0 else 0.1
        sumbu.axhline(y=lat, color="#2a3a4a", linewidth=0.5, alpha=alpha, zorder=1)

    # Label sumbu
    sumbu.set_xticks(range(-180, 181, 60))
    sumbu.set_xticklabels(
        [f"{abs(v)}°{'W' if v < 0 else 'E' if v > 0 else ''}" for v in range(-180, 181, 60)],
        fontsize=7, color="#6a7a8a",
    )
    sumbu.set_yticks(range(-60, 81, 30))
    sumbu.set_yticklabels(
        [f"{abs(v)}°{'S' if v < 0 else 'N' if v > 0 else ''}" for v in range(-60, 81, 30)],
        fontsize=7, color="#6a7a8a",
    )

    # Style spines
    for spine in sumbu.spines.values():
        spine.set_color("#2a3a4a")
        spine.set_linewidth(0.8)

    sumbu.tick_params(colors="#6a7a8a", length=3, width=0.5)


def _gambar_garis_lempeng(sumbu):
    """Gambar garis batas lempeng tektonik sederhana (stilisasi)."""
    # Garis-garis batas lempeng utama (simplified)
    # Ring of Fire (Pasifik)
    ring_pasifik_x = [-180, -160, -140, -130, -120, -110, -100, -90, -85, -80, -78, -75, -70]
    ring_pasifik_y = [55, 52, 50, 45, 35, 20, 15, 12, 5, 0, -10, -25, -45]
    sumbu.plot(ring_pasifik_x, ring_pasifik_y, color="#4a6a5a", linewidth=2.5, alpha=0.6, zorder=2)

    # Mid-Atlantic Ridge
    atlantik_x = [-20, -25, -30, -35, -30, -25, -15, -10, -15, -20, -10]
    atlantik_y = [70, 55, 40, 30, 20, 10, 0, -10, -25, -40, -55]
    sumbu.plot(atlantik_x, atlantik_y, color="#4a6a5a", linewidth=2.5, alpha=0.6, zorder=2)

    # Garis Himalaya / Alpine
    himalaya_x = [-10, 10, 25, 40, 55, 70, 85, 95]
    himalaya_y = [38, 38, 36, 34, 32, 30, 28, 26]
    sumbu.plot(himalaya_x, himalaya_y, color="#4a6a5a", linewidth=2.5, alpha=0.6, zorder=2)

    # Ring of Fire (Pasifik Barat)
    ring_barat_x = [100, 110, 120, 130, 140, 145, 150, 155, 160, 170, 180]
    ring_barat_y = [-10, -8, 0, 10, 25, 35, 40, 45, 48, 52, 55]
    sumbu.plot(ring_barat_x, ring_barat_y, color="#4a6a5a", linewidth=2.5, alpha=0.6, zorder=2)


def _gambar_benua_sederhana(sumbu):
    """Gambar outline benua sangat sederhana (stilisasi)."""
    # Amerika Utara (simplified outline)
    na_x = [-130, -120, -105, -95, -85, -75, -65, -55, -60, -70, -80,
            -90, -105, -115, -125, -140, -160, -165, -145, -130]
    na_y = [45, 35, 30, 28, 30, 35, 45, 48, 55, 58, 60,
            62, 65, 63, 55, 60, 58, 63, 68, 45]
    sumbu.plot(na_x, na_y, color="#3d5a4a", linewidth=1.2, alpha=0.5, zorder=2)

    # Amerika Selatan
    sa_x = [-80, -75, -65, -55, -45, -35, -35, -40, -50, -60, -70, -75, -80]
    sa_y = [10, 5, 0, -5, -10, -15, -30, -40, -50, -55, -45, -20, 10]
    sumbu.plot(sa_x, sa_y, color="#3d5a4a", linewidth=1.2, alpha=0.5, zorder=2)

    # Afrika
    af_x = [-15, -5, 5, 15, 25, 35, 40, 45, 50, 40, 30, 20, 10, 0, -10, -15]
    af_y = [35, 35, 33, 30, 30, 25, 15, 5, -10, -25, -35, -35, -25, -5, 10, 35]
    sumbu.plot(af_x, af_y, color="#3d5a4a", linewidth=1.2, alpha=0.5, zorder=2)

    # Eropa
    eu_x = [-10, 0, 10, 20, 30, 40, 45, 35, 25, 15, 5, -5, -10]
    eu_y = [36, 40, 45, 48, 52, 55, 60, 65, 70, 68, 60, 48, 36]
    sumbu.plot(eu_x, eu_y, color="#3d5a4a", linewidth=1.2, alpha=0.5, zorder=2)

    # Asia (simplified)
    as_x = [40, 55, 70, 85, 100, 110, 120, 130, 140, 140, 130, 120, 105, 80, 60, 45, 40]
    as_y = [55, 50, 40, 30, 22, 20, 25, 35, 45, 55, 60, 65, 70, 72, 68, 62, 55]
    sumbu.plot(as_x, as_y, color="#3d5a4a", linewidth=1.2, alpha=0.5, zorder=2)

    # Australia
    au_x = [115, 125, 135, 145, 150, 153, 148, 140, 130, 120, 115]
    au_y = [-20, -15, -13, -16, -22, -28, -35, -38, -35, -28, -20]
    sumbu.plot(au_x, au_y, color="#3d5a4a", linewidth=1.2, alpha=0.5, zorder=2)


def _gambar_stasiun_atas(sumbu, x, y, nama, warna):
    """Gambar simbol stasiun segitiga pada peta atas."""
    ukuran = 5
    segitiga = plt.Polygon(
        [[x - ukuran, y - ukuran * 0.7],
         [x + ukuran, y - ukuran * 0.7],
         [x, y + ukuran * 0.9]],
        facecolor=warna, edgecolor="white", linewidth=1.5,
        alpha=0.9, zorder=8,
    )
    sumbu.add_patch(segitiga)

    # Titik kecil di tengah
    sumbu.plot(x, y, "o", color="white", markersize=3, zorder=9)

    # Label
    sumbu.text(
        x - 9, y - 6, nama,
        fontsize=14, fontweight="bold", color=warna,
        ha="center", va="top", zorder=9,
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#0d1117",
                  edgecolor=warna, alpha=0.8, linewidth=0.8),
    )


def _gambar_lingkaran_radius(sumbu, cx, cy, radius, warna, label="", alpha=0.6):
    """Gambar lingkaran radius dari stasiun."""
    teta = np.linspace(0, 2 * np.pi, 300)
    px = cx + radius * np.cos(teta)
    py = cy + radius * np.sin(teta)

    sumbu.plot(px, py, color=warna, linewidth=2.2, alpha=alpha, zorder=5)
    # Fill transparan
    sumbu.fill(px, py, color=warna, alpha=0.04, zorder=3)

    if label:
        # Label di atas lingkaran
        sumbu.text(
            cx + radius * 0.6, cy + radius * 0.7, label,
            fontsize=7, color=warna, fontweight="bold", ha="center", va="center",
            zorder=7,
            bbox=dict(boxstyle="round,pad=0.2", facecolor="#0d1117",
                      edgecolor=warna, alpha=0.7, linewidth=0.5),
        )


def _gambar_hiposenter(sumbu, x, y):
    """Gambar simbol hiposenter (bintang) pada peta atas."""
    sumbu.plot(
        x, y, marker="*", markersize=28,
        color="#ff4444", markeredgecolor="#ffcc00",
        markeredgewidth=1.5, zorder=10,
    )
    sumbu.text(
        x, y - 8, "Hiposenter",
        fontsize=10, fontweight="bold", color="#ffcc00",
        ha="center", va="top", zorder=10,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#1a0a0a",
                  edgecolor="#ff4444", alpha=0.9, linewidth=1),
    )


def _hitung_radius_berpotongan(stasiun_list, hiposenter_xy):
    """
    Hitung radius tiap stasiun sebagai jarak Euclidean ke hiposenter,
    sehingga lingkaran-lingkaran pasti berpotongan di titik hiposenter.

    Parameters
    ----------
    stasiun_list : list[dict]
        List stasiun dengan key "x" dan "y".
    hiposenter_xy : tuple[float, float]
        Koordinat (x, y) hiposenter.

    Returns
    -------
    list[float]
        Radius untuk masing-masing stasiun.
    """
    hx, hy = hiposenter_xy
    return [
        np.sqrt((s["x"] - hx) ** 2 + (s["y"] - hy) ** 2)
        for s in stasiun_list
    ]


def _gambar_titik_potong(sumbu, stasiun_list, radius_vis):
    """
    Gambar penanda kecil di titik-titik perpotongan antar dua lingkaran
    untuk memperjelas bahwa lingkaran saling berpotongan.
    """
    for i in range(len(stasiun_list)):
        for j in range(i + 1, len(stasiun_list)):
            titik = _cari_titik_potong_dua_lingkaran(
                stasiun_list[i]["x"], stasiun_list[i]["y"], radius_vis[i],
                stasiun_list[j]["x"], stasiun_list[j]["y"], radius_vis[j],
            )
            for (px, py) in titik:
                sumbu.plot(
                    px, py, "o", color="#ffffff", markersize=5,
                    markeredgecolor="#ffcc00", markeredgewidth=1.2,
                    alpha=0.85, zorder=9,
                )


def _cari_titik_potong_dua_lingkaran(x1, y1, r1, x2, y2, r2):
    """
    Mengembalikan list titik potong [(px, py), ...] dari dua lingkaran.
    Mengembalikan list kosong jika tidak ada perpotongan.
    """
    dx = x2 - x1
    dy = y2 - y1
    d = np.sqrt(dx ** 2 + dy ** 2)

    # Tidak berpotongan
    if d > r1 + r2 + 1e-9 or d < abs(r1 - r2) - 1e-9 or d < 1e-12:
        return []

    a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
    h_sq = r1 ** 2 - a ** 2
    if h_sq < 0:
        h_sq = 0  # numerik
    h = np.sqrt(h_sq)

    mx = x1 + a * dx / d
    my = y1 + a * dy / d

    if h < 1e-9:
        return [(mx, my)]

    return [
        (mx + h * dy / d, my - h * dx / d),
        (mx - h * dy / d, my + h * dx / d),
    ]


def gambar_peta_atas(
    tahapan: int,
    radius_list: list[float] | None = None,
    hiposenter: dict | None = None,
) -> plt.Figure:
    """
    Menggambar peta tampak atas (top-down view) dengan 3 stasiun seismik.

    Radius lingkaran dihitung sebagai jarak Euclidean dari tiap stasiun
    ke titik hiposenter, sehingga ketiga lingkaran **pasti berpotongan**
    di lokasi hiposenter.

    Parameters
    ----------
    tahapan : int
        0 = Stasiun saja
        1 = Stasiun + lingkaran radius pertama
        2 = Semua lingkaran muncul
        3 = Hiposenter ditandai
    radius_list : list[float] | None
        List berisi 3 radius asli (jarak hiposenter per stasiun, dalam km).
        Diperlukan untuk label. Jika hiposenter tersedia, radius visual
        dihitung ulang agar berpotongan di titik hiposenter.
    hiposenter : dict | None
        {"x": float, "y": float, "berhasil": bool} — koordinat hiposenter.
        Diperlukan untuk tahap 3 dan untuk menghitung radius berpotongan.

    Returns
    -------
    matplotlib.figure.Figure
    """
    fig, sumbu = plt.subplots(1, 1, figsize=(12, 7))
    fig.patch.set_facecolor("#0a0a1a")

    # Setup peta
    _gambar_grid_peta(sumbu)
    _gambar_benua_sederhana(sumbu)
    _gambar_garis_lempeng(sumbu)

    # Judul berdasarkan tahapan
    judul_map = {
        0: "Peta Atas — 3 Stasiun Seismik (Siap Mengukur)",
        1: "Peta Atas — Lingkaran Radius Stasiun A",
        2: "Peta Atas — Semua Lingkaran Radius (Trilateration)",
        3: "Peta Atas — Hiposenter Teridentifikasi!",
    }
    sumbu.set_title(
        judul_map.get(tahapan, "Peta Atas"),
        fontsize=13, fontweight="bold", color="white", pad=12,
    )

    stasiun = STASIUN_DEFAULT

    # --- Hitung radius visual yang berpotongan di hiposenter ---
    # Jika hiposenter diketahui, hitung radius = jarak Euclidean ke hiposenter
    # sehingga lingkaran dijamin berpotongan di titik hiposenter.
    if hiposenter and hiposenter.get("berhasil"):
        radius_vis = _hitung_radius_berpotongan(
            stasiun, (hiposenter["x"], hiposenter["y"])
        )
    elif radius_list and len(radius_list) >= 3:
        # Fallback: skala radius proporsional agar cocok di peta
        radius_vis = list(radius_list)
    else:
        radius_vis = None

    # Gambar semua stasiun di semua tahapan
    for s in stasiun:
        _gambar_stasiun_atas(sumbu, s["x"], s["y"], s["nama"], s["warna"])

    # Tahapan 1: Lingkaran radius stasiun A
    if tahapan >= 1 and radius_vis and len(radius_vis) >= 1:
        s = stasiun[0]
        label_r = f"r₁ = {radius_list[0]:.1f} km" if radius_list else ""
        _gambar_lingkaran_radius(
            sumbu, s["x"], s["y"], radius_vis[0], s["warna"],
            label=label_r,
        )

    # Tahapan 2: Semua lingkaran
    if tahapan >= 2 and radius_vis and len(radius_vis) >= 3:
        for i in range(1, 3):  # stasiun B dan C
            s = stasiun[i]
            label_r = f"r{chr(8322 + i)} = {radius_list[i]:.1f} km" if radius_list else ""
            _gambar_lingkaran_radius(
                sumbu, s["x"], s["y"], radius_vis[i], s["warna"],
                label=label_r,
            )

        # Gambar titik-titik perpotongan antar lingkaran
        _gambar_titik_potong(sumbu, stasiun, radius_vis)

    # Tahapan 3: Hiposenter
    if tahapan >= 3 and hiposenter and hiposenter.get("berhasil"):
        _gambar_hiposenter(sumbu, hiposenter["x"], hiposenter["y"])

        # Garis penghubung dari setiap stasiun ke hiposenter
        for s in stasiun:
            sumbu.plot(
                [s["x"], hiposenter["x"]], [s["y"], hiposenter["y"]],
                color=s["warna"], linewidth=1, linestyle="--",
                alpha=0.4, zorder=4,
            )

    # Info box
    if tahapan == 0:
        sumbu.text(
            0.02, 0.02,
            "3 stasiun siap mengukur gelombang seismik\n"
            "Masukkan data tP & tS untuk setiap stasiun",
            transform=sumbu.transAxes, fontsize=8, color="#8899aa",
            va="bottom", ha="left", zorder=11,
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#0d1117",
                      edgecolor="#2a3a4a", alpha=0.9),
        )
    elif tahapan == 3 and hiposenter and hiposenter.get("berhasil"):
        sumbu.text(
            0.02, 0.02,
            f"Hiposenter ditemukan!\n"
            f"Koordinat: ({hiposenter['x']}, {hiposenter['y']})",
            transform=sumbu.transAxes, fontsize=8, color="#6ee7b7",
            va="bottom", ha="left", zorder=11,
            bbox=dict(boxstyle="round,pad=0.4", facecolor="#0d1a12",
                      edgecolor="#2d6a4f", alpha=0.9),
        )

    plt.tight_layout()
    return fig
