import uuid
from datetime import date

from model.sewa import Sewa
from services.sewa_controller import SewaController


def rupiah(nilai: float) -> str:
    return "Rp " + f"{nilai:,.0f}".replace(",", ".")


def baca_angka(prompt: str) -> float:
    return float(input(prompt).strip())


def ya_tidak(prompt: str) -> bool:
    return input(prompt + " (y/n): ").strip().lower() == "y"


class FormPembayaran:
    def __init__(self, controller: SewaController):
        self._ctrl = controller

    def bayar(self, id_pembayaran: str) -> None:
        pemb = self._ctrl.ambil_pembayaran(id_pembayaran)
        if pemb is None:
            print("Tagihan tidak ditemukan.")
            return
        print(f"Tagihan {pemb.id_pembayaran}: {rupiah(pemb.jumlah)}")
        try:
            jumlah = baca_angka("Jumlah yang dibayar: ")
            self._ctrl.proses_pembayaran(id_pembayaran, jumlah)
            print("Pembayaran tercatat. Status: menunggu verifikasi pemilik.")
        except ValueError as e:
            print(f"Gagal: {e}")


class FormSewa:
    def __init__(self, controller: SewaController):
        self._ctrl = controller
        self._form_bayar = FormPembayaran(controller)

    def isi_data_sewa(self, penyewa) -> None:
        id_kamar = input("ID kamar yang disewa: ").strip()
        try:
            durasi = int(input("Durasi sewa (bulan): "))
            data_sewa = Sewa("S" + uuid.uuid4().hex[:8].upper(), penyewa.id_user,
                             id_kamar, date.today(), durasi)
        except ValueError as e:
            print(f"Data tidak valid: {e}")
            return
        id_pembayaran = self._ctrl.proses_pengajuan(data_sewa)
        if id_pembayaran is None:
            print('Kamar Penuh / tidak tersedia.')
            return
        print(f"Pengajuan berhasil. ID tagihan: {id_pembayaran}")
        if ya_tidak("Bayar sekarang?"):          # «include» Melakukan Pembayaran
            self._form_bayar.bayar(id_pembayaran)


class FormVerifikasi:
    def __init__(self, controller: SewaController, pembayaran_dao):
        self._ctrl = controller
        self._dao = pembayaran_dao

    def verifikasi(self) -> None:
        antrean = self._dao.find_menunggu()
        if not antrean:
            print("Tidak ada pembayaran yang menunggu verifikasi.")
            return
        for p in antrean:
            print(f"- {p.id_pembayaran} | {rupiah(p.jumlah)} | dibayar {p.tgl_bayar}")
        id_pembayaran = input("ID pembayaran yang diverifikasi: ").strip()
        valid = ya_tidak("Apakah pembayaran valid?")
        try:
            path = self._ctrl.verifikasi_transaksi(id_pembayaran, valid)
        except ValueError as e:
            print(f"Gagal: {e}")
            return
        if path:
            print(f"Pembayaran valid. Status kamar diperbarui. Kuitansi: {path}")
        else:
            print("Pembayaran ditolak. Penyewa akan menerima pesan pembayaran gagal.")
