# Sistem Kos (PBO, Python + MySQL)

Implementasi use case, class, sequence, dan activity diagram Sistem Kos.

## Menjalankan
1. Aktifkan MySQL (XAMPP/Laragon), lalu jalankan `database/schema.sql`.
2. `pip install -r requirements.txt`
3. Sesuaikan kredensial bila perlu (default root tanpa password), mis.
   `set KOS_DB_PASSWORD=xxx` (Windows) / `export KOS_DB_PASSWORD=xxx` (Linux/Mac).
4. Jalankan dari folder `sistem_kos/`: `python main.py`
5. Uji tanpa MySQL: `python -m unittest discover -s tests -t .`

Akun awal: `admin/admin123`, `pemilik/pemilik123`, `penyewa/penyewa123`.

## Peta diagram -> kode
| Diagram | Kode |
|---|---|
| Class User, Admin, Pemilik, Penyewa | `model/user.py` |
| Class Kamar, Sewa, Pembayaran | `model/kamar.py`, `sewa.py`, `pembayaran.py` |
| KamarDAO/PembayaranDAO + Impl | `dao/` |
| ConnectionHelper | `util/database_connection.py` |
| SewaController | `services/sewa_controller.py` |
| LaporanGenerator, KuitansiPDF | `report/` |
| FormSewa, FormPembayaran, FormVerifikasi | `ui/forms.py` |
| Activity diagram | alur `main.py` -> forms -> `SewaController` |
| Sequence pengajuan | `SewaController.proses_pengajuan` |
| Sequence pembayaran & verifikasi | `proses_pembayaran`, `verifikasi_transaksi` |

Tambahan di luar diagram (dibutuhkan agar semua use case berjalan): `SewaDAO`, `UserDAO`, `BaseDAO`.
