# Sumber Data

Semua file mentah disimpan di `data/raw/` dan tidak diedit dengan tangan,
kecuali file `*_rapi.xlsx` yang disalin manual dari file mentah (lihat catatan).

## Inflasi (target)

| File | Sumber | Tanggal unduh | Catatan |
| --- | --- | --- | --- |
| bps_inflasi_denpasar_2018.xlsx s.d. 2023.xlsx | BPS Provinsi Bali, tabel "Inflasi Bulanan Kota Denpasar, Singaraja, dan Nasional (Persen)": https://bali.bps.go.id/id/statistics-table/2/MzE0IzI=/inflasi-bulanan-kota-denpasar--singaraja--dan-nasional--persen-.html | 20-12-2026 | IHK 2012=100 (2018–2019) dan 2018=100 (2020–2023). Diambil baris Denpasar. |
| bps_inflasi_denpasar_2024.xlsx s.d. 2026.xlsx | BPS Provinsi Bali, tabel "Inflasi Bulanan (month to month) Provinsi Bali (Persen)": https://bali.bps.go.id/en/statistics-table/2/NDAyIzI=/inflation-rate--month-to-month--of-bali-province.html | 20-12-2026 | IHK 2022=100. Diambil baris Kota Denpasar. 2026 sampai November. |
| inflasi_bali_rapi.xlsx | Disalin manual dari file bps_inflasi_denpasar_*.xlsx | 20-12-2026 | Kolom: tahun, bulan, inflasi_mtm. Jan 2018 – Nov 2026 (107 baris). Dicek dengan 7 bulan dari Berita Resmi Statistik BPS. |

## Pariwisata

| File | Sumber | Tanggal unduh | Catatan |
| --- | --- | --- | --- |
| bps_wisman_2018.xlsx s.d. 2026.xlsx | BPS Provinsi Bali, tabel "Jumlah Wisatawan Mancanegara Bulanan ke Bali Menurut Pintu Masuk": https://bali.bps.go.id/en/statistics-table/2/MTA2IzI=/number-of-monthly-foreign-visitor-to-bali-by-gate.html | 20-12-2026 | Diambil baris total. |
| wisman_bali_rapi.xlsx | Disalin manual dari file bps_wisman_*.xlsx | 20-12-2026 | Kolom: tahun, bulan, wisman. Periode 2020–2021 hampir nol karena pandemi. |

## Harga pangan dan Kalender hari raya

| pihps_harian_2018.xlsx s.d. 2026.xlsx | PIHPS Bank Indonesia, Laporan Harian: https://www.bi.go.id/hargapangan | 21-12-2026 | Provinsi Bali, semua kabupaten/kota, semua pasar. Rata-rata bulanan dihitung dari harga harian; hari libur diabaikan. Dipakai sub-komoditas (Beras Kualitas Medium I, dll.) karena baris induk Beras berubah isi mulai 2025. |
| kalender_hari_raya.xlsx | Dibuat dari kalender Bali dan daftar libur nasional | 21-12-2026 | 1 = ada hari raya di bulan itu, 0 = tidak. Galungan berulang tiap 210 hari. |