"""
Fungsi menggambar simulasi lempeng tektonik bertahap (Tahapan 0-4)
menggunakan Matplotlib.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


def _atur_sumbu(sumbu):
    """Konfigurasi dasar sumbu (axes) untuk semua tahapan."""
    sumbu.set_xlim(-2, 22)
    sumbu.set_ylim(-5, 10)
    sumbu.set_aspect("equal")
    sumbu.set_facecolor("#1a1a2e")
    sumbu.set_xticks([])
    sumbu.set_yticks([])
    for garis_tepi in sumbu.spines.values():
        garis_tepi.set_visible(False)


def _gambar_tanah(sumbu):
    """Gambar lapisan tanah/dasar laut."""
    tanah = patches.FancyBboxPatch(
        (-2, -5), 24, 5,
        boxstyle="square,pad=0",
        facecolor="#3d2b1f",
        edgecolor="#5c3d2e",
        linewidth=1.5,
    )
    sumbu.add_patch(tanah)
    # Garis permukaan
    sumbu.plot([-2, 22], [0, 0], color="#7a5c3d", linewidth=2, zorder=3)


def _gambar_lempeng(sumbu, x, y, lebar, tinggi, warna, label, geser_x=0):
    """Gambar satu lempeng tektonik."""
    lempeng = patches.FancyBboxPatch(
        (x + geser_x, y), lebar, tinggi,
        boxstyle="round,pad=0.15",
        facecolor=warna,
        edgecolor="white",
        linewidth=1.5,
        alpha=0.9,
        zorder=4,
    )
    sumbu.add_patch(lempeng)
    sumbu.text(
        x + geser_x + lebar / 2, y + tinggi / 2,
        label, ha="center", va="center",
        fontsize=9, fontweight="bold", color="white", zorder=5,
    )


def _gambar_stasiun(sumbu, x, y, label="Stasiun"):
    """Gambar stasiun seismik."""
    # Tiang
    sumbu.plot([x, x], [y, y + 2], color="#e0e0e0", linewidth=2.5, zorder=5)
    # Antena segitiga
    segitiga = plt.Polygon(
        [[x - 0.6, y + 2], [x + 0.6, y + 2], [x, y + 3]],
        facecolor="#00d4ff", edgecolor="white", linewidth=1, zorder=5,
    )
    sumbu.add_patch(segitiga)
    sumbu.text(
        x, y + 3.5, label, ha="center", va="bottom",
        fontsize=8, color="#00d4ff", fontweight="bold", zorder=5,
    )


def _gambar_hiposenter_samping(sumbu, x, y):
    """Gambar simbol hiposenter (bintang)."""
    sumbu.plot(
        x, y, marker="*", markersize=22,
        color="#ff4444", markeredgecolor="#ffcc00",
        markeredgewidth=1.2, zorder=8,
    )
    sumbu.text(
        x, y + 1.2, "Hiposenter", ha="center", va="bottom",
        fontsize=8, color="#ffcc00", fontweight="bold", zorder=8,
    )


def _gambar_gelombang(sumbu, pusat_x, pusat_y, jari_jari, warna, label, tipe_garis="-"):
    """Gambar lingkaran gelombang seismik."""
    teta = np.linspace(0, 2 * np.pi, 200)
    pos_x = pusat_x + jari_jari * np.cos(teta)
    pos_y = pusat_y + jari_jari * np.sin(teta)
    sumbu.plot(pos_x, pos_y, color=warna, linewidth=2, linestyle=tipe_garis, alpha=0.7, zorder=6)
    sumbu.text(
        pusat_x + jari_jari * 0.7, pusat_y + jari_jari * 0.7, label,
        ha="center", va="center", fontsize=7,
        color=warna, fontweight="bold", zorder=7,
        bbox=dict(boxstyle="round,pad=0.2", facecolor="#1a1a2e", edgecolor=warna, alpha=0.8),
    )


def gambar_tahapan(tahapan: int) -> plt.Figure:
    """
    Menggambar simulasi lempeng tektonik berdasarkan tahapan.

    Parameters
    -
    tahapan : int
        0 = Diam, 1 = Pergeseran, 2 = Gempa, 3 = Tiba di Stasiun, 4 = Selesai

    Returns
    -
    matplotlib.figure.Figure
    """
    fig, sumbu = plt.subplots(1, 1, figsize=(12, 5))
    fig.patch.set_facecolor("#0f0f23")
    _atur_sumbu(sumbu)
    _gambar_tanah(sumbu)

    # Posisi stasiun seismik
    stasiun_x = 18
    stasiun_y = 0

    # Posisi hiposenter (titik tumbukan)
    hiposenter_x = 9.0
    hiposenter_y = 0.5

    if tahapan == 0:
        #  Tahapan 0: Diam - dua lempeng berdampingan 
        sumbu.set_title(
            "Tahapan 0 — Lempeng Diam (Idle)",
            fontsize=13, fontweight="bold", color="white", pad=12,
        )
        _gambar_lempeng(sumbu, 1, 0, 7, 3, "#e76f51", "Lempeng A\n(Oseanik)")
        _gambar_lempeng(sumbu, 9, 0, 7, 3, "#2a9d8f", "Lempeng B\n(Kontinental)")
        _gambar_stasiun(sumbu, stasiun_x, stasiun_y)

        # Panah arah potensial
        sumbu.annotate(
            "", xy=(8.2, 1.5), xytext=(6.5, 1.5),
            arrowprops=dict(arrowstyle="->", color="#ffcc00", lw=2),
            zorder=6,
        )
        sumbu.annotate(
            "", xy=(8.8, 1.5), xytext=(10.5, 1.5),
            arrowprops=dict(arrowstyle="->", color="#ffcc00", lw=2),
            zorder=6,
        )

    elif tahapan == 1:
        #  Tahapan 1: Pergeseran - lempeng bertumbukan 
        sumbu.set_title(
            "Tahapan 1 — Lempeng Bergeser & Bertumbukan",
            fontsize=13, fontweight="bold", color="white", pad=12,
        )
        # Lempeng A bergeser ke kanan, menumpuk di bawah
        _gambar_lempeng(sumbu, 1, 0, 7, 3, "#e76f51", "Lempeng A\n(Oseanik)", geser_x=1.5)
        # Lempeng B sedikit terangkat
        _gambar_lempeng(sumbu, 9, 0.8, 7, 3, "#2a9d8f", "Lempeng B\n(Kontinental)", geser_x=-0.5)
        _gambar_stasiun(sumbu, stasiun_x, stasiun_y)

        # Efek tumbukan
        for i in range(5):
            sudut = np.random.uniform(0, 2 * np.pi)
            perubahan_x = np.cos(sudut) * np.random.uniform(0.3, 1.0)
            perubahan_y = np.sin(sudut) * np.random.uniform(0.3, 1.0)
            sumbu.plot(
                hiposenter_x + perubahan_x, hiposenter_y + perubahan_y, "o",
                color="#ffcc00", markersize=3, alpha=0.7, zorder=7,
            )

    elif tahapan == 2:
        #  Tahapan 2: Gempa - gelombang muncul 
        sumbu.set_title(
            "Tahapan 2 — Gempa! Gelombang Seismik Muncul",
            fontsize=13, fontweight="bold", color="white", pad=12,
        )
        _gambar_lempeng(sumbu, 1, 0, 7, 3, "#e76f51", "Lempeng A", geser_x=1.5)
        _gambar_lempeng(sumbu, 9, 0.8, 7, 3, "#2a9d8f", "Lempeng B", geser_x=-0.5)
        _gambar_stasiun(sumbu, stasiun_x, stasiun_y)
        _gambar_hiposenter_samping(sumbu, hiposenter_x, hiposenter_y)

        # Gelombang P (biru, lebih cepat → jari-jari lebih besar)
        _gambar_gelombang(sumbu, hiposenter_x, hiposenter_y, 3.5, "#00bfff", "Gel. P", tipe_garis="-")
        # Gelombang S (merah, lebih lambat → jari-jari lebih kecil)
        _gambar_gelombang(sumbu, hiposenter_x, hiposenter_y, 2.0, "#ff4444", "Gel. S", tipe_garis="--")

    elif tahapan == 3:
        #  Tahapan 3: Gelombang tiba di stasiun 
        sumbu.set_title(
            "Tahapan 3 — Gelombang Tiba di Stasiun Seismik",
            fontsize=13, fontweight="bold", color="white", pad=12,
        )
        _gambar_lempeng(sumbu, 1, 0, 7, 3, "#e76f51", "Lempeng A", geser_x=1.5)
        _gambar_lempeng(sumbu, 9, 0.8, 7, 3, "#2a9d8f", "Lempeng B", geser_x=-0.5)
        _gambar_stasiun(sumbu, stasiun_x, stasiun_y)
        _gambar_hiposenter_samping(sumbu, hiposenter_x, hiposenter_y)

        jarak_ke_stasiun = stasiun_x - hiposenter_x  # ~9

        # Gelombang P sudah menyentuh stasiun
        _gambar_gelombang(sumbu, hiposenter_x, hiposenter_y, jarak_ke_stasiun, "#00bfff", "Gel. P (tP tercatat)")
        # Gelombang S hampir menyentuh stasiun
        _gambar_gelombang(sumbu, hiposenter_x, hiposenter_y, jarak_ke_stasiun * 0.7, "#ff4444", "Gel. S", tipe_garis="--")

        # Penanda tP
        sumbu.annotate(
            "tP tercatat!",
            xy=(stasiun_x, 3), xytext=(stasiun_x - 2, 6),
            fontsize=9, color="#00bfff", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#00bfff", lw=1.5),
            zorder=9,
        )

    elif tahapan == 4:
        #  Tahapan 4: Selesai - kedua gelombang sudah tiba 
        sumbu.set_title(
            "Tahapan 4 — Simulasi Selesai (tP & tS Tercatat)",
            fontsize=13, fontweight="bold", color="white", pad=12,
        )
        _gambar_lempeng(sumbu, 1, 0, 7, 3, "#e76f51", "Lempeng A", geser_x=1.5)
        _gambar_lempeng(sumbu, 9, 0.8, 7, 3, "#2a9d8f", "Lempeng B", geser_x=-0.5)
        _gambar_stasiun(sumbu, stasiun_x, stasiun_y)
        _gambar_hiposenter_samping(sumbu, hiposenter_x, hiposenter_y)

        jarak_ke_stasiun = stasiun_x - hiposenter_x

        # Kedua gelombang melewati stasiun
        _gambar_gelombang(sumbu, hiposenter_x, hiposenter_y, jarak_ke_stasiun + 1.5, "#00bfff", "Gel. P")
        _gambar_gelombang(sumbu, hiposenter_x, hiposenter_y, jarak_ke_stasiun, "#ff4444", "Gel. S (tS tercatat)", tipe_garis="--")

        # Penanda tS
        sumbu.annotate(
            "tS tercatat!",
            xy=(stasiun_x, 2.5), xytext=(stasiun_x - 2, 5.5),
            fontsize=9, color="#ff4444", fontweight="bold",
            arrowprops=dict(arrowstyle="->", color="#ff4444", lw=1.5),
            zorder=9,
        )

        pass

    plt.tight_layout()
    return fig
