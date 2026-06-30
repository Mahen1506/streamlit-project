"""
Konstanta kecepatan gelombang P & S berdasarkan jenis material batuan.
Kecepatan dalam satuan km/s.
"""

# Pilihan material dengan kecepatan gelombang P (vp) dan S (vs)
PILIHAN_MATERIAL = {
    "Batu Sedimen": {
        # km/s
        "kec_p": 3.0,
        "kec_s": 1.5,
        "deskripsi": "Batuan sedimen (pasir, lempung, batu kapur)"
    },
    "Batuan Beku": {
        "kec_p": 6.0,
        "kec_s": 3.5,
        "deskripsi": "Batuan beku (granit, basalt)"
    },
    "Mantel": {
        "kec_p": 8.1,
        "kec_s": 4.5,
        "deskripsi": "Lapisan mantel bumi bagian atas"
    },
}

DAFTAR_NAMA_MATERIAL = list(PILIHAN_MATERIAL.keys())
