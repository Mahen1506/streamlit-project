"""
Algoritma Trilateration untuk menentukan lokasi hiposenter gempa
dari 3 stasiun seismik.

Setiap stasiun memiliki posisi (x, y) dan radius (jarak ke hiposenter)
yang dihitung dari selisih waktu tiba gelombang P dan S.
Perpotongan 3 lingkaran menentukan lokasi hiposenter.
"""

import numpy as np


def hitung_trilateration(
    stasiun: list[dict],
    radius: list[float],
) -> dict:
    """
    Menghitung posisi hiposenter menggunakan trilateration dari 3 stasiun.

    Parameters
    ----------
    stasiun : list[dict]
        List berisi 3 dict, masing-masing {"x": float, "y": float, "nama": str}
    radius : list[float]
        List berisi 3 radius (jarak hiposenter) dari tiap stasiun.

    Returns
    -------
    dict
        {
            "berhasil": bool,
            "x": float | None,
            "y": float | None,
            "kesalahan": str | None
        }

    Algoritma:
    ----------
    Diberikan 3 lingkaran:
        (x - x1)^2 + (y - y1)^2 = r1^2   ... (1)
        (x - x2)^2 + (y - y2)^2 = r2^2   ... (2)
        (x - x3)^2 + (y - y3)^2 = r3^2   ... (3)

    Kurangkan (1) dari (2) dan (1) dari (3) untuk mendapat
    sistem linear 2 persamaan 2 variabel, lalu selesaikan.
    Jika hasilnya tidak konsisten, gunakan least-squares.
    """

    # Validasi jumlah stasiun dan radius
    if len(stasiun) != 3 or len(radius) != 3:
        return {
            "berhasil": False,
            "x": None,
            "y": None,
            "kesalahan": "Diperlukan tepat 3 stasiun dan 3 radius",
        }

    # Validasi radius positif
    for i, r in enumerate(radius):
        if r <= 0:
            return {
                "berhasil": False,
                "x": None,
                "y": None,
                "kesalahan": f"Radius stasiun {stasiun[i]['nama']} harus positif",
            }

    # Ekstrak koordinat
    x1, y1 = stasiun[0]["x"], stasiun[0]["y"]
    x2, y2 = stasiun[1]["x"], stasiun[1]["y"]
    x3, y3 = stasiun[2]["x"], stasiun[2]["y"]
    r1, r2, r3 = radius[0], radius[1], radius[2]

    # Bentuk sistem linear dari pengurangan persamaan lingkaran:
    # (2) - (1):  2(x2-x1)x + 2(y2-y1)y = r1^2 - r2^2 + x2^2 - x1^2 + y2^2 - y1^2
    # (3) - (1):  2(x3-x1)x + 2(y3-y1)y = r1^2 - r3^2 + x3^2 - x1^2 + y3^2 - y1^2

    A = np.array([
        [2 * (x2 - x1), 2 * (y2 - y1)],
        [2 * (x3 - x1), 2 * (y3 - y1)],
    ])

    b = np.array([
        r1**2 - r2**2 + x2**2 - x1**2 + y2**2 - y1**2,
        r1**2 - r3**2 + x3**2 - x1**2 + y3**2 - y1**2,
    ])

    # Cek apakah matriks singular (3 stasiun segaris)
    det = np.linalg.det(A)
    if abs(det) < 1e-10:
        return {
            "berhasil": False,
            "x": None,
            "y": None,
            "kesalahan": "3 stasiun segaris, tidak dapat menentukan hiposenter",
        }

    # Selesaikan dengan least-squares (lstsq) agar robust
    # bahkan jika 3 lingkaran tidak berpotongan sempurna
    hasil, _, _, _ = np.linalg.lstsq(A, b, rcond=None)

    hipo_x = round(float(hasil[0]), 2)
    hipo_y = round(float(hasil[1]), 2)

    return {
        "berhasil": True,
        "x": hipo_x,
        "y": hipo_y,
        "kesalahan": None,
    }
