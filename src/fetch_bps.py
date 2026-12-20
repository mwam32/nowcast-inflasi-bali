import os
import requests
from dotenv import load_dotenv

# 1. Baca kunci dari file .env
load_dotenv()
KEY = os.getenv("BPS_KEY")
if KEY is None:
    raise SystemExit("BPS_KEY tidak ditemukan. Cek file .env di folder utama project.")

# 2. Siapkan alamat permintaan
DOMAIN = "5100"   # kode wilayah BPS: 5100 = Provinsi Bali
url = f"https://webapi.bps.go.id/v1/api/list/model/var/domain/{DOMAIN}/key/{KEY}/"

# 3. Kirim permintaan ke server BPS
respon = requests.get(url, timeout=30)
print("Kode status:", respon.status_code)

# 4. Baca jawabannya
jawaban = respon.json()
print("Status data:", jawaban.get("data-availability"))

info_halaman, daftar_variabel = jawaban["data"]
print("Jumlah halaman:", info_halaman.get("pages"))
print("Jumlah variabel:", info_halaman.get("total"))
print()

# 5. Tampilkan nomor dan judul setiap tabel di halaman pertama
for v in daftar_variabel:
    print(v["var_id"], "-", v["title"])