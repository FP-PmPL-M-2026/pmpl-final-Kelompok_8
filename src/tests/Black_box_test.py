from datetime import date, timedelta
from io import StringIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from main import jalankan_aplikasi
from repositories.repositori_json import RepositoriJson


class TestBlackBoxSubTrackCLI(unittest.TestCase):
    """Menguji aplikasi SubTrack CLI dari sudut pandang pengguna (input -> output)."""

    def setUp(self) -> None:
        self.berkas_sementara = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.berkas_sementara.close()
        self.jalur_json = self.berkas_sementara.name

    def tearDown(self) -> None:
        Path(self.jalur_json).unlink(missing_ok=True)

    def simulasikan_interaksi_cli(self, daftar_input: list[str]) -> str:
        """Menjalankan aplikasi dengan simulasi ketikan pengguna dan menangkap output layar."""
        repositori_uji = RepositoriJson(self.jalur_json)
        tangkapan_layar = StringIO()

        with (
            patch("main.RepositoriJson", return_value=repositori_uji),
            patch("builtins.input", side_effect=daftar_input),
            patch("sys.stdout", new=tangkapan_layar),
        ):
            jalankan_aplikasi()

        return tangkapan_layar.getvalue()

    def test_bb01_tambah_dan_lihat_langganan_valid(self) -> None:
        """BB-01: Menambah langganan valid (H+3) lalu membuka tabel ringkasan."""
        besok = (date.today() + timedelta(days=3)).isoformat()
        skenario_input = [
            "1",
            "Netflix Premium",
            "186000",
            "bulanan",
            besok,
            "2",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)

        self.assertIn("[Sukses] Layanan 'Netflix Premium' berhasil disimpan", output)
        self.assertIn("SEGERA (H-7)", output)
        self.assertIn("Estimasi Pengeluaran Tahunan : Rp 2.232.000", output)

    def test_bb02_validasi_nominal_negatif(self) -> None:
        """BB-02: Memasukkan biaya bernilai negatif pada menu tambah data."""
        skenario_input = [
            "1",
            "Spotify",
            "-50000",
            "bulanan",
            "2026-12-25",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)
        self.assertIn("[Gagal] Nominal harga harus lebih besar dari 0.", output)

    def test_bb03_validasi_nominal_non_angka(self) -> None:
        """BB-03: Memasukkan teks huruf pada kolom nominal biaya."""
        skenario_input = [
            "1",
            "Spotify",
            "lima puluh ribu",
            "bulanan",
            "2026-12-25",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)
        self.assertIn("[Gagal]", output)

    def test_bb04_validasi_format_tanggal_tidak_valid(self) -> None:
        """BB-04: Memasukkan format tanggal terbalik (DD-MM-YYYY)."""
        skenario_input = [
            "1",
            "iCloud+",
            "15000",
            "bulanan",
            "25-12-2026",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)
        self.assertIn("[Gagal] Format tanggal tidak valid. Gunakan YYYY-MM-DD.", output)

    def test_bb05_pilihan_menu_di_luar_jangkauan(self) -> None:
        """BB-05: Memilih angka atau huruf di luar opsi menu 1-5."""
        skenario_input = [
            "9",
            "abc",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)
        self.assertIn("[Peringatan] Pilihan tidak valid. Silakan pilih angka 1 hingga 5.", output)

    def test_bb06_perbarui_tanggal_id_tidak_ditemukan(self) -> None:
        """BB-06: Memperbarui jadwal tagihan dengan ID yang tidak terdaftar."""
        skenario_input = [
            "3",
            "sub-999999",
            "2027-01-15",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)
        self.assertIn("[Info] ID langganan tidak ditemukan.", output)

    def test_bb07_hapus_id_tidak_ditemukan(self) -> None:
        """BB-07: Menghapus layanan menggunakan ID yang tidak ada."""
        skenario_input = [
            "4",
            "sub-000000",
            "5",
        ]

        output = self.simulasikan_interaksi_cli(skenario_input)
        self.assertIn("[Info] ID langganan tidak ditemukan.", output)


if __name__ == "__main__":
    unittest.main()
