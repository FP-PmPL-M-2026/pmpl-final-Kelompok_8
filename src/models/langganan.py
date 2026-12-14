from dataclasses import dataclass
from datetime import date

JUMLAH_BULAN_SETAHUN = 12
BATAS_HARI_PERINGATAN = 7
BATAS_MINIMAL_HARI_AKTIF = 0


@dataclass
class Langganan:
    """Merepresentasikan entitas satu layanan berlangganan digital."""

    id_langganan: str
    nama_layanan: str
    harga: float
    siklus_tagihan: str  # Nilai valid: "bulanan" atau "tahunan"
    tanggal_tagihan_berikutnya: date

    def hitung_biaya_tahunan(self) -> float:
        """Mengonversi biaya langganan menjadi estimasi pengeluaran satu tahun."""
        if self.siklus_tagihan == "bulanan":
            return self.harga * JUMLAH_BULAN_SETAHUN
        return self.harga

    def hitung_sisa_hari(self, tanggal_acuan: date | None = None) -> int:
        """Menghitung selisih hari dari tanggal acuan menuju tanggal jatuh tempo."""
        hari_ini = tanggal_acuan or date.today()
        return (self.tanggal_tagihan_berikutnya - hari_ini).days

    def apakah_segera_jatuh_tempo(self, tanggal_acuan: date | None = None) -> bool:
        """Menentukan apakah tagihan masuk dalam rentang peringatan H-7."""
        sisa_hari = self.hitung_sisa_hari(tanggal_acuan)
        return BATAS_MINIMAL_HARI_AKTIF <= sisa_hari <= BATAS_HARI_PERINGATAN

    def ke_dictionary(self) -> dict:
        """Mengubah objek menjadi dictionary agar siap diserialisasi ke JSON."""
        return {
            "id_langganan": self.id_langganan,
            "nama_layanan": self.nama_layanan,
            "harga": self.harga,
            "siklus_tagihan": self.siklus_tagihan,
            "tanggal_tagihan_berikutnya": self.tanggal_tagihan_berikutnya.isoformat(),
        }

    @classmethod
    def dari_dictionary(cls, data: dict) -> "Langganan":
        """Membentuk kembali objek Langganan dari data dictionary JSON."""
        return cls(
            id_langganan=data["id_langganan"],
            nama_layanan=data["nama_layanan"],
            harga=float(data["harga"]),
            siklus_tagihan=data["siklus_tagihan"],
            tanggal_tagihan_berikutnya=date.fromisoformat(
                data["tanggal_tagihan_berikutnya"]
            ),
        )
