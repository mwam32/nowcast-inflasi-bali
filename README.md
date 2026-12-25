# Nowcasting Inflasi Bulanan Bali dengan Harga Pangan Harian

## Pertanyaan
Seberapa akurat harga pangan harian (PIHPS Bank Indonesia) dan data pariwisata
dapat menebak inflasi bulanan Provinsi Bali sebelum BPS merilisnya,
dibanding tebakan sederhana "sama dengan bulan lalu"?

## Status
Sedang dikerjakan (Desember 2026 – Januari 2027).

## Hasil sementara
Baseline (periode uji Jan 2022 – Nov 2026, 59 bulan, rolling-origin):
- Rata-rata 12 bulan terakhir: MAE 0,330 poin persen (baseline terkuat)
- Naive ("sama dengan bulan lalu"): MAE 0,417
- Seasonal naive ("sama dengan bulan yang sama tahun lalu"): MAE 0,434