"""
Manajemen riwayat (history) untuk menyimpan parameter input dan hasil kalkulasi gempa.
"""

import os
import json
from datetime import datetime

# Menentukan lokasi file history.json di root project (satu tingkat di atas folder core)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HISTORY_FILE = os.path.join(BASE_DIR, "history.json")

def muat_history() -> list:
    """
    Memuat riwayat perhitungan dari file JSON.
    Mengembalikan list berisi dict data history terurut dari yang terbaru (indeks 0).
    """
    if not os.path.exists(HISTORY_FILE):
        return []
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
            return []
    except (json.JSONDecodeError, IOError):
        return []

def simpan_ke_history(
    material: str,
    kec_p: float,
    kec_s: float,
    waktu_p: float,
    waktu_s: float,
    hasil_jarak: float,
    selisih_waktu: float
) -> None:
    """
    Menyimpan data parameter dan hasil perhitungan baru ke dalam history.
    Data ditambahkan di awal list (indeks 0) sebagai entry terbaru.
    """
    riwayat = muat_history()
    
    entry_baru = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "material": material,
        "kec_p": kec_p,
        "kec_s": kec_s,
        "waktu_p": waktu_p,
        "waktu_s": waktu_s,
        "hasil_jarak": hasil_jarak,
        "selisih_waktu": selisih_waktu
    }
    
    # Masukkan ke indeks paling depan agar data terbaru dibaca di index 0
    riwayat.insert(0, entry_baru)
    
    # Membatasi history (misal maks 50 entri) untuk efisiensi penyimpanan
    riwayat = riwayat[:50]
    
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(riwayat, f, indent=4, ensure_ascii=False)
    except IOError:
        pass

def hapus_history() -> None:
    """
    Menghapus seluruh riwayat perhitungan dengan mengosongkan file JSON.
    """
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)
    except IOError:
        pass
