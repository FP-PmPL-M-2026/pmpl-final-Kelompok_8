from datetime import date
import uuid
from models.langganan import JUMLAH_BULAN_SETAHUN, Langganan
from repositories.repositori_json import RepositoriJson

SIKLUS_VALID = ("bulanan", "tahunan")
PANJANG_ID_UNIK = 6
BATAS_HARGA_MINIMAL = 0


class LayananPelacak:
    """Mengelola aturan bisnis, validasi masukan, dan kalkulasi keuangan langganan."""

    def __init__(self, repositori: RepositoriJson) -> None:
        # Dependency injection diterapkan agar repositori mudah diganti saat unit testing
        self.repositori = repositori

    def validasi_masukan_langganan(
        self,
        nama_layanan: str,
        harga: float,
        siklus_tagihan: str,
        tanggal_teks: str,
    ) -> date:
        """Memvalidasi masukan sebelum objek dibuat guna mencegah data korup."""
        if not nama_layanan or not nama_layanan.strip():
            raise ValueError("Nama layanan tidak boleh kosong.")

        if harga <= BATAS_HARGA_MINIMAL:
            raise ValueError("Nominal harga harus lebih besar dari 0.")

        if siklus_tagihan not in SIKLUS_VALID:
            raise ValueError("Siklus tagihan harus berupa 'bulanan' atau 'tahunan'.")

        return self.urai_tanggal_iso(tanggal_teks)

    def urai_tanggal_iso(self, tanggal_teks: str) -> date:
        """Mengonversi string YYYY-MM-DD menjadi objek date dengan pesan galat ramah."""
        try:
            return date.fromisoformat(tanggal_teks.strip())
        except ValueError as galat:
            raise ValueError("Format tanggal tidak valid. Gunakan YYYY-MM-DD.") from galat

    def tambah_langganan(
        self,
        nama_layanan: str,
        harga: float,
        siklus_tagihan: str,
        tanggal_teks: str,
    ) -> Langganan:
        """Menambahkan layanan baru ke penyimpanan setelah lolos seluruh aturan validasi."""
        siklus_bersih = siklus_tagihan.strip().lower()
        tanggal_sah = self.validasi_masukan_langganan(
            nama_layanan, harga, siklus_bersih, tanggal_teks
        )

        langganan_baru = Langganan(
            id_langganan=f"sub-{uuid.uuid4().hex[:PANJANG_ID_UNIK]}",
            nama_layanan=nama_layanan.strip(),
            harga=float(harga),
            siklus_tagihan=siklus_bersih,
            tanggal_tagihan_berikutnya=tanggal_sah,
        )

        daftar_saat_ini = self.repositori.muat_semua()
        daftar_saat_ini.append(langganan_baru)
        self.repositori.simpan_semua(daftar_saat_ini)
        return langganan_baru

    def ambil_semua_terurut(self) -> list[Langganan]:
        """Mengembalikan daftar langganan terurut dari jatuh tempo paling dekat."""
        daftar = self.repositori.muat_semua()
        return sorted(daftar, key=lambda item: item.tanggal_tagihan_berikutnya)

    def hitung_ringkasan_biaya(self) -> dict[str, float]:
        """Menghitung total akumulasi pengeluaran rutin per bulan dan per tahun."""
        daftar = self.repositori.muat_semua()
        total_tahunan = sum(item.hitung_biaya_tahunan() for item in daftar)
        total_bulanan = total_tahunan / JUMLAH_BULAN_SETAHUN
        return {
            "total_bulanan": total_bulanan,
            "total_tahunan": total_tahunan,
        }

    def ambil_peringatan_jatuh_tempo(
        self, tanggal_acuan: date | None = None
    ) -> list[Langganan]:
        """Menyaring layanan yang akan jatuh tempo dalam kurun waktu H-7."""
        daftar_terurut = self.ambil_semua_terurut()
        return [
            item
            for item in daftar_terurut
            if item.apakah_segera_jatuh_tempo(tanggal_acuan)
        ]

    def perbarui_tanggal_tagihan(
        self, id_langganan: str, tanggal_baru_teks: str
    ) -> bool:
        """Memperbarui jadwal jatuh tempo berikutnya untuk layanan yang telah diperpanjang."""
        tanggal_baru = self.urai_tanggal_iso(tanggal_baru_teks)
        daftar = self.repositori.muat_semua()

        for item in daftar:
            if item.id_langganan == id_langganan.strip():
                item.tanggal_tagihan_berikutnya = tanggal_baru
                self.repositori.simpan_semua(daftar)
                return True
        return False

    def hapus_langganan(self, id_langganan: str) -> bool:
        """Menghapus layanan dari daftar penyimpanan berdasarkan ID."""
        daftar_awal = self.repositori.muat_semua()
        daftar_tersisa = [
            item
            for item in daftar_awal
            if item.id_langganan != id_langganan.strip()
        ]

        if len(daftar_tersisa) == len(daftar_awal):
            return False

        self.repositori.simpan_semua(daftar_tersisa)
        return True
