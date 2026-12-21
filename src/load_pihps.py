import glob
import pandas as pd

# Baris komoditas yang dipakai (nama persis seperti di file PIHPS).
# Dipakai sub-komoditas, bukan baris induk "Beras", karena isi baris induk
# berubah mulai 2025 (BI menambah Beras Kualitas Bawah I dan II).
KOMODITAS = {
    "Beras Kualitas Medium I": "beras",
    "Daging Ayam Ras Segar": "daging_ayam",
    "Telur Ayam Ras Segar": "telur_ayam",
    "Bawang Merah Ukuran Sedang": "bawang_merah",
    "Cabai Merah Besar": "cabai_merah",
    "Cabai Rawit Merah": "cabai_rawit",
}


def baca_satu_file(path):
    """Membaca satu file PIHPS (Laporan Harian) jadi tabel panjang."""
    df = pd.read_excel(path, header=None, dtype=str)
    judul = df.iloc[0].tolist()                       # baris 0 = judul kolom (tanggal)
    df["komoditas"] = df[1].str.strip()               # kolom 1 = nama komoditas
    df = df[df["komoditas"].isin(KOMODITAS)]          # ambil 6 komoditas saja

    baris = []
    for _, r in df.iterrows():
        for k in range(2, len(judul)):                # kolom 2 dst = tanggal
            tanggal = pd.to_datetime(str(judul[k]).replace(" ", ""), dayfirst=True)
            nilai = str(r[k]).strip().replace(",", "")
            harga = pd.to_numeric(nilai, errors="coerce")   # "-" otomatis jadi kosong
            baris.append({
                "bulan": tanggal.to_period("M").to_timestamp(),   # tanggal 1 tiap bulan
                "tanggal_catat": tanggal,
                "komoditas": KOMODITAS[r["komoditas"]],
                "harga": harga,
            })
    return pd.DataFrame(baris)


def baca_semua(folder="../data/raw"):
    """Membaca semua file pihps_harian_*.xlsx jadi satu tabel harian."""
    files = sorted(glob.glob(f"{folder}/pihps_harian_*.xlsx"))
    return pd.concat([baca_satu_file(f) for f in files], ignore_index=True)


def rata_bulanan(harian):
    """Rata-rata harga per bulan per komoditas (hari libur yang kosong diabaikan)."""
    tabel = harian.pivot_table(index="bulan", columns="komoditas",
                               values="harga", aggfunc="mean")
    return tabel.asfreq("MS")   # bulan yang sama sekali tidak ada data tetap muncul (kosong)