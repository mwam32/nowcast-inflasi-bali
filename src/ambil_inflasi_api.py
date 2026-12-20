import os
import time
import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
KEY = os.getenv("BPS_KEY")
DOMAIN = "5100"   # Provinsi Bali


def ambil_tabel(var_id, tahun):
    """Mengambil satu tabel BPS untuk satu tahun, lalu mengubahnya jadi tabel rapi."""
    th = tahun - 1900   # kode tahun BPS: 2018 -> 118
    url = (f"https://webapi.bps.go.id/v1/api/list/model/data/lang/ind/"
           f"domain/{DOMAIN}/var/{var_id}/th/{th}/key/{KEY}/")
    jawaban = requests.get(url, timeout=30).json()

    if jawaban.get("data-availability") != "available":
        print(f"var {var_id} tahun {tahun}: data tidak tersedia")
        return pd.DataFrame()

    isi = jawaban["datacontent"]   # angka-angkanya, dengan kunci gabungan kode
    turvar = jawaban.get("turvar") or [{"val": 0, "label": ""}]
    baris = []
    for wilayah in jawaban["vervar"]:          # Denpasar, Singaraja, dst.
        for tv in turvar:
            for t in jawaban["tahun"]:
                for bln in jawaban["turtahun"]:  # Januari ... Desember, Tahunan
                    kunci = f"{wilayah['val']}{var_id}{tv['val']}{t['val']}{bln['val']}"
                    if kunci in isi:
                        baris.append({
                            "wilayah": wilayah["label"],
                            "tahun": int(t["label"]),
                            "bulan": int(bln["val"]),
                            "nama_bulan": bln["label"],
                            "inflasi_mtm_api": isi[kunci],
                        })

    if not baris:   # kalau gagal menyusun tabel, tampilkan petunjuk
        print(f"var {var_id} tahun {tahun}: struktur berbeda. Contoh isi:")
        print(list(isi.items())[:3])
        print("vervar:", jawaban["vervar"][:3])
        print("turtahun:", jawaban["turtahun"][:3])
    return pd.DataFrame(baris)


semua = []
for tahun in range(2018, 2024):
    semua.append(ambil_tabel(314, tahun))
    time.sleep(1)   # jeda 1 detik supaya tidak membebani server
for tahun in range(2024, 2027):
    semua.append(ambil_tabel(402, tahun))
    time.sleep(1)

data = pd.concat(semua, ignore_index=True)
denpasar = data[data["wilayah"].str.contains("Denpasar", case=False)]
denpasar = denpasar[denpasar["bulan"].between(1, 12)]   # buang kolom "Tahunan"
denpasar = denpasar.sort_values(["tahun", "bulan"])

denpasar.to_csv("data/raw/api_inflasi_denpasar.csv", index=False)
print(denpasar.head(12))
print("Jumlah bulan:", len(denpasar))