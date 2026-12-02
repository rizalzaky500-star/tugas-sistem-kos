import uuid

import mysql.connector

from dao.kamar_dao_impl import KamarDAOImpl
from dao.pembayaran_dao_impl import PembayaranDAOImpl
from dao.sewa_dao_impl import SewaDAOImpl
from dao.user_dao_impl import UserDAOImpl
from model.kamar import Kamar
from model.user import Penyewa, Pemilik, hash_password
from report.kuitansi_pdf import KuitansiPDF
from services.sewa_controller import SewaController
from ui.forms import FormPembayaran, FormSewa, FormVerifikasi, rupiah


# ---------------------------------------------------------------- menu per peran
def tampil_kamar(daftar) -> None:
    if not daftar:
        print("(tidak ada kamar)")
    for k in daftar:
        status = "tersedia" if k.status_tersedia else "terisi"
        print(f"- {k.id_kamar} | No. {k.nomor_kamar} | {rupiah(k.harga)}/bulan | {status}")


def menu_penyewa(user, ctx) -> None:
    form_sewa = FormSewa(ctx["controller"])
    form_bayar = FormPembayaran(ctx["controller"])
    while True:
        print("\n[PENYEWA] 1.Cari Kamar 2.Ajukan Sewa 3.Bayar Tagihan 4.Riwayat Pembayaran 0.Logout")
        pilih = input("Pilih: ").strip()
        if pilih == "1":
            tampil_kamar(ctx["kamar_dao"].find_tersedia())
        elif pilih == "2":
            form_sewa.isi_data_sewa(user)
        elif pilih == "3":
            belum = [p for p in ctx["pembayaran_dao"].find_by_penyewa(user.id_user) if p.tgl_bayar is None]
            for p in belum:
                print(f"- {p.id_pembayaran} | {rupiah(p.jumlah)}")
            if belum:
                form_bayar.bayar(input("ID tagihan: ").strip())
            else:
                print("Tidak ada tagihan.")
        elif pilih == "4":
            for p in ctx["pembayaran_dao"].find_by_penyewa(user.id_user):
                info = f"{p.id_pembayaran} | {rupiah(p.jumlah)} | {p.status_teks()}"
                if p.status_verifikasi:
                    info += f" | kuitansi: {ctx['controller'].path_kuitansi(p.id_pembayaran)}"
                elif p.status_verifikasi is False:
                    info += " | pembayaran gagal"
                print("-", info)
        elif pilih == "0":
            return


def menu_pemilik(user, ctx) -> None:
    form_ver = FormVerifikasi(ctx["controller"], ctx["pembayaran_dao"])
    dao = ctx["kamar_dao"]
    while True:
        print("\n[PEMILIK] 1.Lihat Kamar 2.Tambah Kamar 3.Ubah Harga 4.Hapus Kamar "
              "5.Verifikasi Transaksi 0.Logout")
        pilih = input("Pilih: ").strip()
        try:
            if pilih == "1":
                tampil_kamar(dao.find_all())
            elif pilih == "2":
                kamar = Kamar(input("ID kamar: ").strip(), input("Nomor kamar: ").strip(),
                              float(input("Harga/bulan: ")), True)
                dao.insert(kamar, user.id_user)
                print("Kamar ditambahkan.")
            elif pilih == "3":
                kamar = dao.find_by_id(input("ID kamar: ").strip())
                if kamar is None:
                    print("Kamar tidak ditemukan.")
                else:
                    kamar.harga = float(input("Harga baru: "))
                    dao.update(kamar)
                    print("Harga diperbarui.")
            elif pilih == "4":
                dao.delete(input("ID kamar: ").strip())
                print("Kamar dihapus.")
            elif pilih == "5":
                form_ver.verifikasi()
            elif pilih == "0":
                return
        except ValueError as e:
            print(f"Input tidak valid: {e}")
        except mysql.connector.Error as e:
            print(f"Operasi database gagal: {e}")


def menu_admin(user, ctx) -> None:
    dao = ctx["user_dao"]
    while True:
        print("\n[ADMIN] 1.Lihat Pengguna 2.Tambah Pengguna 3.Hapus Pengguna 0.Logout")
        pilih = input("Pilih: ").strip()
        try:
            if pilih == "1":
                for u in dao.find_all():
                    print(f"- {u.id_user} | {u.nama} | {u.username} | {u.get_role()}")
            elif pilih == "2":
                role = input("Peran (pemilik/penyewa): ").strip().lower()
                id_user = "U" + uuid.uuid4().hex[:5].upper()
                nama, username = input("Nama: ").strip(), input("Username: ").strip()
                sandi = hash_password(input("Password: "))
                if role == "pemilik":
                    baru = Pemilik(id_user, nama, username, sandi,
                                   input("No. rekening: "), input("Nama bank: "))
                elif role == "penyewa":
                    baru = Penyewa(id_user, nama, username, sandi,
                                   input("Kontak darurat: "), input("Pekerjaan: "))
                else:
                    print("Peran tidak dikenal.")
                    continue
                dao.insert(baru)
                print(f"Pengguna ditambahkan (ID {id_user}).")
            elif pilih == "3":
                dao.delete(input("ID pengguna: ").strip())
                print("Pengguna dihapus.")
            elif pilih == "0":
                return
        except mysql.connector.Error as e:
            print(f"Operasi database gagal: {e}")


MENU_PER_PERAN = {"Admin": menu_admin, "Pemilik": menu_pemilik, "Penyewa": menu_penyewa}


# ---------------------------------------------------------------- titik masuk
def main() -> None:
    kamar_dao, pembayaran_dao = KamarDAOImpl(), PembayaranDAOImpl()
    user_dao = UserDAOImpl()
    controller = SewaController(kamar_dao, pembayaran_dao, SewaDAOImpl(), user_dao, KuitansiPDF())
    ctx = {"kamar_dao": kamar_dao, "pembayaran_dao": pembayaran_dao,
           "user_dao": user_dao, "controller": controller}

    print("=== SISTEM KOS ===")
    try:
        while True:
            username = input("\nUsername (kosong = keluar): ").strip()
            if not username:
                break
            user = user_dao.find_by_username(username)
            if user is None or not user.login(input("Password: ")):
                print("Username atau password salah.")
                continue
            print(f"Selamat datang, {user.nama} ({user.get_role()})")
            MENU_PER_PERAN[user.get_role()](user, ctx)   # polimorfisme: menu sesuai peran
            user.logout()
    except mysql.connector.Error as e:
        print(f"Gagal mengakses database: {e}\nPastikan MySQL aktif dan schema.sql sudah dijalankan.")
    except PermissionError:
        print("File PDF sedang dibuka program lain. Tutup lalu coba lagi.")


if __name__ == "__main__":
    main()
