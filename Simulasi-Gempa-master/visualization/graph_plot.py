"""
Fungsi menggambar grafik Selisih Waktu vs Jarak (kurva umum)
menggunakan Matplotlib dan NumPy.
"""

import matplotlib.pyplot as plt
import numpy as np


def buat_grafik_selisih_waktu(
    kec_p: float,
    kec_s: float,
    detik_maks: float = 50.0,
    masukan_selisih_waktu: float = None,
    hasil_jarak: float = None,
) -> plt.Figure:
    """
    Membuat grafik hubungan Selisih Waktu (Δt) terhadap Jarak.

    Parameters
    kec_p : float
        Kecepatan gelombang P (km/s).
    kec_s : float
        Kecepatan gelombang S (km/s).
    detik_maks : float
        Batas maksimum sumbu X (detik). Default 50.
    masukan_selisih_waktu : float or None
        Jika ada, tambahkan penanda pada grafik.
    hasil_jarak : float or None
        Jika ada, tambahkan penanda pada grafik.

    Returns
    matplotlib.figure.Figure
    """
    # untuk apa
    fig, sumbu = plt.subplots(1, 1, figsize=(10, 6))
    fig.patch.set_facecolor("#0f0f23")
    sumbu.set_facecolor("#1a1a2e")

    # Kurva utama
    # Rumus: d = Δt * (kec_p * kec_s) / (kec_p - kec_s)
    if kec_p > kec_s and kec_p > 0 and kec_s > 0:
        gradien = (kec_p * kec_s) / (kec_p - kec_s)
        nilai_dt = np.linspace(0, detik_maks, 500)
        nilai_jarak = nilai_dt * gradien

        sumbu.plot(
            nilai_dt, nilai_jarak,
            color="#00d4ff", linewidth=2.5, label=f"d = Δt × {gradien:.2f} km/s",
            zorder=4,
        )

        # Area di bawah kurva
        sumbu.fill_between(
            nilai_dt, nilai_jarak,
            alpha=0.08, color="#00d4ff", zorder=2,
        )

        # Penanda titik hasil perhitungan
        if masukan_selisih_waktu is not None and hasil_jarak is not None:
            sumbu.scatter(
                masukan_selisih_waktu, hasil_jarak,
                color="#ff4444", s=150, zorder=6,
                edgecolors="white", linewidths=1.5,
                label=f"Hasil: Δt={masukan_selisih_waktu}s → d={hasil_jarak} km",
            )
            # Garis bantu putus-putus
            sumbu.plot(
                [masukan_selisih_waktu, masukan_selisih_waktu], [0, hasil_jarak],
                color="#ff4444", linestyle="--", linewidth=1, alpha=0.6, zorder=3,
            )
            sumbu.plot(
                [0, masukan_selisih_waktu], [hasil_jarak, hasil_jarak],
                color="#ff4444", linestyle="--", linewidth=1, alpha=0.6, zorder=3,
            )

    else:
        sumbu.text(
            0.5, 0.5,
            "Masukkan Vp dan Vs yang valid\n(Vp > Vs > 0)",
            transform=sumbu.transAxes, ha="center", va="center",
            fontsize=14, color="#ffcc00",
            bbox=dict(boxstyle="round,pad=0.5", facecolor="#264653", edgecolor="#ffcc00"),
        )

    # Styling
    sumbu.set_xlabel("Δt  (selisih waktu tiba P & S, detik)", fontsize=11, color="white", labelpad=10)
    sumbu.set_ylabel("Jarak  d  (km)", fontsize=11, color="white", labelpad=10)
    sumbu.set_title(
        "Grafik  Δt  vs  Jarak Hiposenter",
        fontsize=14, fontweight="bold", color="white", pad=15,
    )

    sumbu.tick_params(colors="white", labelsize=9)
    sumbu.grid(True, alpha=0.15, color="white")

    for garis_tepi in sumbu.spines.values():
        garis_tepi.set_color("#333355")

    sumbu.legend(
        loc="upper left", fontsize=9,
        facecolor="#1a1a2e", edgecolor="#333355",
        labelcolor="white",
    )

    # Kotak info kecepatan
    teks_info = f"Vp = {kec_p} km/s\nVs = {kec_s} km/s"
    sumbu.text(
        0.98, 0.05, teks_info,
        transform=sumbu.transAxes, ha="right", va="bottom",
        fontsize=9, color="#aaaaaa",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#1a1a2e", edgecolor="#333355", alpha=0.9),
    )

    plt.tight_layout()
    return fig
