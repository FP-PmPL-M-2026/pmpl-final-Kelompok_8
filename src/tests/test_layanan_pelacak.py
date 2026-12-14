from datetime import date, timedelta
from pathlib import Path
import tempfile
import unittest
from repositories.repositori_json import RepositoriJson
from services.layanan_pelacak import LayananPelacak


class TestLayananPelacak(unittest.TestCase):
    """Menguji logika bisnis SubTrack CLI secara terisolasi menggunakan berkas sementara."""

    def setUp(self) -> None:
        self.berkas_sementara = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
        self.berkas_sementara.close()
        self.repositori = RepositoriJson(self.berkas_sementara.name)
        self.layanan = LayananPelacak(self.repositori)

    def tearDown(self) -> None:
        Path(self.berkas_sementara.name).unlink(missing_ok=True)

    def test_konversi_biaya_bulanan_ke_tahunan(self) -> None:
        item = self.layanan.tambah_langganan("Spotify", 50000, "bulanan", "2026-12-25")
        self.assertEqual(item.hitung_biaya_tahunan(), 600000.0)

    def test_deteksi_peringatan_jatuh_tempo_h7(self) -> None:
        hari_ini = date(2026, 12, 12)
        lima_hari_lagi = (hari_ini + timedelta(days=5)).isoformat()
        dua_puluh_hari_lagi = (hari_ini + timedelta(days=20)).isoformat()

        self.layanan.tambah_langganan("Netflix", 186000, "bulanan", lima_hari_lagi)
        self.layanan.tambah_langganan("iCloud", 15000, "bulanan", dua_puluh_hari_lagi)

        peringatan = self.layanan.ambil_peringatan_jatuh_tempo(tanggal_acuan=hari_ini)
        self.assertEqual(len(peringatan), 1)
        self.assertEqual(peringatan[0].nama_layanan, "Netflix")

    def test_tolak_harga_negatif(self) -> None:
        with self.assertRaises(ValueError):
            self.layanan.tambah_langganan("YouTube", -10000, "bulanan", "2026-12-20")

    def test_tolak_format_tanggal_salah(self) -> None:
        with self.assertRaises(ValueError):
            self.layanan.tambah_langganan("Canva", 95000, "bulanan", "31-12-2026")


if __name__ == "__main__":
    unittest.main()
