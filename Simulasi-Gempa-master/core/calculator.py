"""
Algoritma hitung jarak hiposenter berdasarkan selisih waktu tempuh
gelombang P dan S, serta validasi input pengguna.
"""


def hitung_jarak(waktu_p: float, waktu_s: float, kec_p: float, kec_s: float) -> dict:
    """
    Menghitung jarak hiposenter dari data waktu tempuh gelombang P dan S.

    Parameters
    waktu_p : float
        Waktu tiba gelombang P (detik).
    waktu_s : float
        Waktu tiba gelombang S (detik).
    kec_p : float
        Kecepatan gelombang P (km/s).
    kec_s : float
        Kecepatan gelombang S (km/s).

    Returns
    -
    dict
        {
            "berhasil": bool,
            "jarak": float | None,          # dalam km, dibulatkan 2 desimal
            "selisih_waktu": float | None,  # selisih waktu (detik)
            "kesalahan": str | None
        }
    """

    #  Validasi 1: Kecepatan harus positif 
    if kec_p <= 0 or kec_s <= 0:
        return {
            "berhasil": False,
            "jarak": None,
            "selisih_waktu": None,
            "kesalahan": "Kecepatan harus positif",
        }

    #  Validasi 2: Vp harus lebih besar dari Vs 
    if kec_p <= kec_s:
        return {
            "berhasil": False,
            "jarak": None,
            "selisih_waktu": None,
            "kesalahan": "Vp harus lebih besar dari Vs",
        }

    #  Validasi 3: Waktu gelombang S harus lebih lambat dari P 
    if waktu_s <= waktu_p:
        return {
            "berhasil": False,
            "jarak": None,
            "selisih_waktu": None,
            "kesalahan": "Waktu gelombang S harus lebih lambat dari P",
        }

    #  Hitung Selisih Waktu 
    selisih_waktu = waktu_s - waktu_p

    #  Hitung Pembagi 
    pembagi = (1.0 / kec_s) - (1.0 / kec_p)

    #  Hitung Jarak 
    jarak = selisih_waktu / pembagi

    return {
        "berhasil": True,
        "jarak": round(jarak, 2),
        "selisih_waktu": round(selisih_waktu, 2),
        "kesalahan": None,
    }
