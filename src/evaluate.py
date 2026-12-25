import numpy as np
import pandas as pd


def rolling_eval(panel, fungsi_tebak, mulai="2022-01-01", target="inflasi_mtm"):
    """Untuk setiap bulan uji t: latih dengan data SEBELUM t, lalu tebak bulan t."""
    hasil = []
    for t in panel.loc[mulai:].index:
        latih = panel.loc[:t].iloc[:-1]      # semua bulan sebelum t
        baris_t = panel.loc[[t]]             # data bulan t (harga bulan t sudah diketahui)
        tebakan = fungsi_tebak(latih, baris_t)
        hasil.append({"bulan": t, "aktual": baris_t[target].iloc[0], "tebakan": tebakan})
    hasil = pd.DataFrame(hasil).set_index("bulan")
    selisih = hasil["aktual"] - hasil["tebakan"]
    skor = {"MAE": selisih.abs().mean(), "RMSE": np.sqrt((selisih ** 2).mean())}
    return hasil, skor


def tebak_naive(latih, baris_t):
    """Tebakan: sama dengan bulan lalu."""
    return latih["inflasi_mtm"].iloc[-1]


def tebak_seasonal_naive(latih, baris_t):
    """Tebakan: sama dengan bulan yang sama tahun lalu."""
    return latih["inflasi_mtm"].iloc[-12]

def tebak_rata_rata(latih, baris_t):
    """Tebakan: rata-rata inflasi 12 bulan terakhir."""
    return latih["inflasi_mtm"].iloc[-12:].mean()