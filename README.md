# Nowcasting Inflasi Bulanan Kota Denpasar dengan Harga Pangan Harian

![Tes data](https://github.com/mwam32/nowcast-inflasi-bali/actions/workflows/tes.yml/badge.svg)

**Temuan utama:** dengan harga pangan harian PIHPS Bank Indonesia sampai tanggal 15, inflasi bulanan Kota Denpasar dapat ditebak sekitar dua minggu sebelum rilis BPS, dengan kesalahan (MAE) **sekitar 21% lebih kecil** daripada baseline rata-rata 12 bulan (0,260 vs 0,330 poin persen; pengujian Januari 2022–November 2026, 59 bulan).

📄 **Laporan lengkap (PDF):** [reports/laporan_nowcast_inflasi_denpasar.pdf](reports/laporan_nowcast_inflasi_denpasar.pdf)

![Akurasi nowcast menurut hari dalam bulan](reports/figures/07_akurasi_menurut_hari.png)

## Pertanyaan

Seberapa akurat inflasi bulanan Kota Denpasar dapat ditebak pada pertengahan bulan, hanya dengan data yang sudah tersedia saat itu, sebelum BPS merilis angka resminya?

## Hasil utama

| Model | Data yang dipakai | MAE | Lebih baik dari baseline |
|---|---|---|---|
| Rata-rata 12 bulan (baseline) | Inflasi 12 bulan terakhir | 0,330 | — |
| Ridge, sebulan penuh | Harga sebulan penuh, wisman, hari raya, inflasi bulan lalu | 0,267 | 19,0% |
| **Ridge, awal bulan (skenario utama)** | **Harga tanggal 1–15, hari raya, inflasi bulan lalu** | **0,260** | **21,2%** |
| Ridge tanpa harga | Hari raya, inflasi bulan lalu | 0,317 | 3,9% |

- Ridge awal bulan lebih akurat daripada baseline di **kelima tahun uji** dan lebih dekat ke angka aktual pada **37 dari 59 bulan** (uji tanda p ≈ 0,07).
- **Harga pangan adalah sumber akurasi.** Tanpa harga, model hampir tidak lebih baik dari baseline. Daging ayam ras dan cabai rawit adalah faktor paling berpengaruh.
- Akurasi hampir tidak berubah antara tanggal 5 dan akhir bulan: informasi harga yang berguna sudah tersedia di awal bulan.
- Model yang lebih kompleks tidak lebih baik: LightGBM hanya 6,3% dan SARIMAX 9,0% lebih baik dari baseline.

![Nowcast vs aktual](reports/figures/04_nowcast_vs_aktual.png)

## Data

| Data | Sumber | Periode |
|---|---|---|
| Inflasi bulanan (mtm) Kota Denpasar | BPS Provinsi Bali (divalidasi dengan BPS WebAPI: 107/107 bulan identik) | Jan 2018–Nov 2026 |
| Harga harian 6 komoditas pangan | PIHPS Bank Indonesia, laporan harian, semua pasar | Jan 2018–Nov 2026 |
| Kunjungan wisatawan mancanegara | BPS Provinsi Bali | Jan 2018–Nov 2026 |
| Kalender hari raya | Galungan, Nyepi, Idul Fitri, Natal–Tahun Baru | Jan 2018–Nov 2026 |

Detail sumber dan tanggal unduh: [data/SUMBER_DATA.md](data/SUMBER_DATA.md). Kota Denpasar dipakai karena inflasi Provinsi Bali (gabungan empat kota) baru tersedia sejak 2024.

## Metode

- **Baseline:** naive, seasonal naive, dan rata-rata 12 bulan (pembanding utama).
- **Model:** SARIMAX, Ridge, dan LightGBM.
- **Pengujian rolling-origin:** untuk setiap bulan uji, model hanya dilatih dengan data sebelum bulan itu.
- **Model awal bulan:** hanya memakai data yang tersedia pada tanggal 15. Skenario ini ditetapkan sebelum hasil pengujian dilihat.
- **Uji ketahanan:** enam skenario (normal, tanpa masa COVID-19, periode uji mulai 2024, tanpa hari raya, tanpa inflasi bulan lalu, hanya harga pangan).

## Keterbatasan

- Periode uji pendek (59 bulan); keunggulan perlu dikonfirmasi dengan data 2027 dan seterusnya.
- Keunggulan turun menjadi sekitar 6% bila masa COVID-19 dikeluarkan dari data latih.
- Perubahan harga yang diatur pemerintah (misalnya tarif listrik) tidak tertangkap; inilah penyebab dua kesalahan terbesar (Januari dan Maret 2025).
- Cakupan hanya Kota Denpasar.

## Struktur repo

~~~text
data/raw/          data mentah (BPS, PIHPS harian, kalender)
data/processed/    panel siap model dan hasil nowcast
notebooks/         00 cek data → 01 eksplorasi → 02 model → 03 interpretasi → 04 nowcast awal bulan
src/               pembaca data PIHPS, evaluasi rolling-origin, pengambil data BPS
reports/           laporan PDF, grafik, dan tabel hasil
tests/             tes otomatis panel data (dijalankan GitHub Actions)
notes.md           catatan latar belakang dan sumber
~~~

## Cara menjalankan

~~~powershell
git clone https://github.com/mwam32/nowcast-inflasi-bali.git
cd nowcast-inflasi-bali
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
~~~

Lalu buka notebook di folder `notebooks/` secara berurutan (00 sampai 04). Data mentah sudah tersedia di `data/raw/`. Kunci API BPS hanya diperlukan untuk menjalankan ulang validasi dengan BPS WebAPI: daftar di webapi.bps.go.id, lalu buat file `.env` berisi `BPS_KEY=kunci_kamu` (file ini tidak ikut di-commit).

Menjalankan tes:

~~~powershell
python -m pytest
~~~

## Penulis

Made Wijanta Ananta Maharthara — Statistika dan Sains Data, IPB University

## Lisensi

MIT. Lihat [LICENSE](LICENSE).
