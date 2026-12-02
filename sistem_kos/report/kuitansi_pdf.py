import os

from reportlab.lib import colors
from reportlab.lib.pagesizes import A5
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from report.laporan_generator import LaporanGenerator


class KuitansiPDF(LaporanGenerator):
    """data = {"pembayaran": Pembayaran, "nama_penyewa": str, "nomor_kamar": str, "durasi": int}"""

    def __init__(self, judul: str = "Kuitansi Pembayaran Sewa Kamar Kos"):
        self._judul = judul

    def generate(self, data: dict, path: str) -> None:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        p = data["pembayaran"]
        styles = getSampleStyleSheet()
        doc = SimpleDocTemplate(path, pagesize=A5, title=self._judul)
        jumlah = f"Rp {p.jumlah:,.0f}".replace(",", ".")
        baris = [
            ["No. Kuitansi", p.id_pembayaran],
            ["Tanggal Bayar", p.tgl_bayar.strftime("%d-%m-%Y") if p.tgl_bayar else "-"],
            ["Nama Penyewa", data["nama_penyewa"]],
            ["Nomor Kamar", data["nomor_kamar"]],
            ["Durasi Sewa", f"{data['durasi']} bulan"],
            ["Jumlah", jumlah],
            ["Status", "LUNAS (terverifikasi pemilik)"],
        ]
        tabel = Table(baris, colWidths=[4 * cm, 7 * cm])
        tabel.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E0F2F1")),
            ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ]))
        doc.build([Paragraph(self._judul, styles["Title"]), Spacer(1, 0.5 * cm), tabel])
