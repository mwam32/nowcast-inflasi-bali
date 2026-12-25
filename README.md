# Nowcasting Inflasi Bulanan Bali dengan Harga Pangan Harian

Dengan harga pangan harian sampai pertengahan bulan, inflasi bulanan Kota Denpasar dapat ditebak sekitar dua minggu sebelum rilis BPS, dengan kesalahan 21% lebih kecil dari baseline.

![Tes data](https://github.com/mwam32/nowcast-inflasi-bali/actions/workflows/tes.yml/badge.svg)

![Nowcast vs inflasi aktual](reports/figures/04_nowcast_vs_aktual.png)

## Pertanyaan
Seberapa akurat harga pangan harian (PIHPS Bank Indonesia) dan data pariwisata
dapat menebak inflasi bulanan Provinsi Bali sebelum BPS merilisnya,
dibanding tebakan sederhana "sama dengan bulan lalu"?

## Status
Selesai dikerjakan.

## Hasil sementara
Baseline (periode uji Jan 2022 – Nov 2026, 59 bulan, rolling-origin):
- Rata-rata 12 bulan terakhir: MAE 0,330 poin persen (baseline terkuat)
- Naive ("sama dengan bulan lalu"): MAE 0,417
- Seasonal naive ("sama dengan bulan yang sama tahun lalu"): MAE 0,434

Model (periode uji yang sama):
- **Ridge: MAE 0,267 poin persen, sekitar 19% lebih kecil dari baseline terkuat**,
  dan menang di kelima tahun uji (2022–2026)
- SARIMAX: MAE 0,300 | LightGBM: MAE 0,310

Kesalahan terbesar terjadi pada Januari dan Maret 2025, saat inflasi digerakkan
perubahan tarif listrik (administered prices) yang tidak tercakup data harga pangan.

Uji ketahanan: Ridge lebih baik dari baseline di keenam skenario. Harga pangan saja
sudah memberi perbaikan ~21%; hari raya, wisman, dan inflasi bulan lalu tidak menambah
akurasi. Keunggulan turun ke ~6% bila masa COVID dibuang dari data latih.

Nowcast awal bulan: dengan harga pangan sampai tanggal 15, Ridge 21% lebih akurat dari
baseline (MAE 0,260 vs 0,330), sekitar dua minggu sebelum rilis BPS.