import json
from pathlib import Path
from models.langganan import Langganan

NAMA_BERKAS_DEFAULT = "langganan.json"
ENCODING_UTF8 = "utf-8"
INDENTASI_JSON = 2


class RepositoriJson:
    """Bertanggung jawab atas penyimpanan permanen data langganan ke berkas JSON."""

    def __init__(self, jalur_berkas: str = NAMA_BERKAS_DEFAULT) -> None:
        self.jalur_berkas = Path(jalur_berkas)

    def muat_semua(self) -> list[Langganan]:
        """Membaca seluruh daftar langganan dari berkas lokal."""
        if not self.jalur_berkas.exists():
            # Kembalikan daftar kosong saat aplikasi baru pertama kali dijalankan
            return []

        isi_berkas = self.jalur_berkas.read_text(encoding=ENCODING_UTF8)
        if not isi_berkas.strip():
            return []

        daftar_mentah = json.loads(isi_berkas)
        return [Langganan.dari_dictionary(item) for item in daftar_mentah]

    def simpan_semua(self, daftar_langganan: list[Langganan]) -> None:
        """Menulis ulang seluruh daftar langganan ke berkas lokal."""
        data_terserialisasi = [item.ke_dictionary() for item in daftar_langganan]
        teks_json = json.dumps(
            data_terserialisasi,
            indent=INDENTASI_JSON,
            ensure_ascii=False,
        )
        self.jalur_berkas.write_text(teks_json, encoding=ENCODING_UTF8)
