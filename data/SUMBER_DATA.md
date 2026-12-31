# Sumber Data

Semua file mentah disimpan di `data/raw/` dan tidak diedit dengan tangan, kecuali file `*_rapi.xlsx` yang disalin manual dari file mentah (lihat catatan).

## Inflasi (target)

| File | Sumber | Tanggal unduh | Catatan |
| --- | --- | --- | --- |
| `bps_inflasi_2018.xlsx.xlsx` s.d. `bps_inflasi_2023.xlsx.xlsx` | BPS Provinsi Bali, tabel "Inflasi Bulanan Kota Denpasar, Singaraja, dan Nasional (Persen)": https://bali.bps.go.id/id/statistics-table/2/MzE0IzI=/inflasi-bulanan-kota-denpasar--singaraja--dan-nasional--persen-.html | 20-12-2026 | IHK 2012=100 (2018–2019) dan 2018=100 (2020–2023). Diambil baris Denpasar. |
| `bps_inflasi_2024.xlsx.xlsx` s.d. `bps_inflasi_2026.xlsx.xlsx` | BPS Provinsi Bali, tabel "Inflasi Bulanan (month to month) Provinsi Bali (Persen)": https://bali.bps.go.id/en/statistics-table/2/NDAyIzI=/inflation-rate--month-to-month--of-bali-province.html | 20-12-2026 | IHK 2022=100. Diambil baris Kota Denpasar. 2026 sampai November. |
| `inflasi_bali_rapi.xlsx` | Disalin manual dari file `bps_inflasi_*` | 20-12-2026 | Kolom: tahun, bulan, inflasi_mtm. Jan 2018–Nov 2026 (107 baris), Kota Denpasar. Dicek dengan 7 bulan dari Berita Resmi Statistik BPS. |
| `api_inflasi_denpasar.csv` | BPS WebAPI (`src/ambil_inflasi_api.py`) | 21-12-2026 | Validasi silang: identik dengan `inflasi_bali_rapi.xlsx` untuk 107 dari 107 bulan. |

## Pariwisata

| File | Sumber | Tanggal unduh | Catatan |
| --- | --- | --- | --- |
| `bps_wisman_2018.xlsx.xlsx` s.d. `bps_wisman_2026.xlsx.xlsx` | BPS Provinsi Bali, tabel "Jumlah Wisatawan Mancanegara Bulanan ke Bali Menurut Pintu Masuk": https://bali.bps.go.id/en/statistics-table/2/MTA2IzI=/number-of-monthly-foreign-visitor-to-bali-by-gate.html | 20-12-2026 | Diambil baris total. |
| `wisman_bali_rapi.xlsx` | Disalin manual dari file `bps_wisman_*` | 20-12-2026 | Kolom: tahun, bulan, wisman. Periode 2020–2021 hampir nol karena pandemi. |

## Harga pangan

| File | Sumber | Tanggal unduh | Catatan |
| --- | --- | --- | --- |
| `pihps_harian_2018.xlsx` s.d. `pihps_harian_2026.xlsx` | PIHPS Bank Indonesia, Laporan Harian: https://www.bi.go.id/hargapangan | 21-12-2026 | Provinsi Bali, semua kabupaten/kota, semua pasar. Rata-rata bulanan dihitung dari harga harian; hari libur diabaikan. Dipakai sub-komoditas (Beras Kualitas Medium I, dll.) karena baris induk Beras berubah isi mulai 2025. |
| `pihps_bali_2018.xlsx.xlsx` s.d. `pihps_bali_2026.xlsx.xlsx` | PIHPS Bank Indonesia, Laporan Bulanan | 21-12-2026 | **Tidak dipakai.** Laporan bulanan hanya mencatat harga hari kerja pertama, sehingga 14 bulan kosong. Disimpan untuk dokumentasi; diganti laporan harian di atas. |

## Kalender hari raya

| File | Sumber | Tanggal dibuat | Catatan |
| --- | --- | --- | --- |
| `kalender_hari_raya.xlsx` | Kalender Bali dan daftar libur nasional | 21-12-2026 | 1 = ada hari raya di bulan itu, 0 = tidak. Kolom: Galungan, Nyepi, Idul Fitri, Natal–Tahun Baru. Galungan berulang tiap 210 hari. Tanggal Galungan dan Nyepi diverifikasi dengan Kalender Bali Digital (https://m.kalenderbali.org). |
