from models.langganan import Langganan
from repositories.repositori_json import RepositoriJson
from services.layanan_pelacak import LayananPelacak

LEBAR_GARIS_TABEL = 88
LEBAR_GARIS_MENU = 104

BANNER_SUBTRACK = r"""
 ░▒▓███████▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░▒▓████████▓▒░▒▓███████▓▒░ ░▒▓██████▓▒░ ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ 
 ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓███████▓▒░  ░▒▓█▓▒░   ░▒▓███████▓▒░░▒▓████████▓▒░▒▓█▓▒░      ░▒▓███████▓▒░  
       ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░      ░▒▓█▓▒░░▒▓█▓▒░ 
       ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ 
░▒▓███████▓▒░ ░▒▓██████▓▒░░▒▓███████▓▒░  ░▒▓█▓▒░   ░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░ 
""".strip("\n")


def format_rupiah(nominal: float) -> str:
    """Memformat angka desimal menjadi tampilan mata uang Rupiah yang mudah dibaca."""
    return f"Rp {nominal:,.0f}".replace(",", ".")


def tampilkan_menu_utama() -> None:
    """Mencetak banner ASCII dan daftar pilihan menu interaktif pada terminal."""
    print("\n" + "=" * LEBAR_GARIS_MENU)
    print(BANNER_SUBTRACK)
    print("=" * LEBAR_GARIS_MENU)
    print("   PENGELOLA & PELACAK LANGGANAN DIGITAL")
    print("-" * LEBAR_GARIS_MENU)
    print("1. Tambah Langganan Baru")
    print("2. Lihat Daftar & Ringkasan Biaya")
    print("3. Perbarui Tanggal Tagihan")
    print("4. Hapus Langganan")
    print("5. Keluar")
    print("-" * LEBAR_GARIS_MENU)


def tampilkan_peringatan_h7(daftar_peringatan: list[Langganan]) -> None:
    """Menampilkan sorotan peringatan jika ada tagihan jatuh tempo dalam 7 hari."""
    if not daftar_peringatan:
        return

    print("\n[!] PERINGATAN JATUH TEMPO (<= 7 HARI KE DEPAN):")
    for item in daftar_peringatan:
        sisa_hari = item.hitung_sisa_hari()
        keterangan_hari = "HARI INI" if sisa_hari == 0 else f"{sisa_hari} hari lagi"
        print(
            f"    -> {item.nama_layanan} ({format_rupiah(item.harga)}) "
            f"- Jatuh tempo: {item.tanggal_tagihan_berikutnya} ({keterangan_hari})"
        )


def tampilkan_tabel_langganan(layanan: LayananPelacak) -> None:
    """Menampilkan seluruh daftar langganan dalam tabel rapi beserta total biaya."""
    daftar = layanan.ambil_semua_terurut()
    if not daftar:
        print("\nBelum ada data langganan yang tersimpan.")
        return

    tampilkan_peringatan_h7(layanan.ambil_peringatan_jatuh_tempo())

    print("\n" + "-" * LEBAR_GARIS_TABEL)
    print(
        f"{'ID':<11} | {'Layanan':<18} | {'Biaya':<14} | "
        f"{'Siklus':<8} | {'Jatuh Tempo':<12} | {'Status':<12}"
    )
    print("-" * LEBAR_GARIS_TABEL)

    for item in daftar:
        status = "SEGERA (H-7)" if item.apakah_segera_jatuh_tempo() else "Aman"
        print(
            f"{item.id_langganan:<11} | "
            f"{item.nama_layanan[:18]:<18} | "
            f"{format_rupiah(item.harga):<14} | "
            f"{item.siklus_tagihan:<8} | "
            f"{item.tanggal_tagihan_berikutnya.isoformat():<12} | "
            f"{status:<12}"
        )

    print("-" * LEBAR_GARIS_TABEL)
    ringkasan = layanan.hitung_ringkasan_biaya()
    print(f"Estimasi Pengeluaran Bulanan : {format_rupiah(ringkasan['total_bulanan'])}")
    print(f"Estimasi Pengeluaran Tahunan : {format_rupiah(ringkasan['total_tahunan'])}")
    print("-" * LEBAR_GARIS_TABEL)


def alur_tambah_langganan(layanan: LayananPelacak) -> None:
    """Memandu pengguna memasukkan data layanan baru dan menangani kesalahan input."""
    print("\n--- Tambah Langganan Baru ---")
    nama = input("Nama Layanan (misal: Netflix)       : ")
    harga_teks = input("Nominal Biaya (angka saja)          : ")
    siklus = input("Siklus Tagihan (bulanan/tahunan)    : ")
    tanggal = input("Tanggal Tagihan Berikut (YYYY-MM-DD): ")

    try:
        harga_angka = float(harga_teks)
        hasil = layanan.tambah_langganan(nama, harga_angka, siklus, tanggal)
        print(f"\n[Sukses] Layanan '{hasil.nama_layanan}' berhasil disimpan (ID: {hasil.id_langganan}).")
    except ValueError as galat:
        print(f"\n[Gagal] {galat}")


def alur_perbarui_tanggal(layanan: LayananPelacak) -> None:
    """Memandu pengguna memperbarui tanggal perpanjangan layanan berdasarkan ID."""
    tampilkan_tabel_langganan(layanan)
    id_target = input("\nMasukkan ID Langganan yang ingin diperbarui: ")
    tanggal_baru = input("Masukkan Tanggal Tagihan Baru (YYYY-MM-DD) : ")

    try:
        berhasil = layanan.perbarui_tanggal_tagihan(id_target, tanggal_baru)
        if berhasil:
            print("\n[Sukses] Tanggal tagihan berhasil diperbarui.")
        else:
            print("\n[Info] ID langganan tidak ditemukan.")
    except ValueError as galat:
        print(f"\n[Gagal] {galat}")


def alur_hapus_langganan(layanan: LayananPelacak) -> None:
    """Memandu pengguna menghapus layanan berdasarkan ID."""
    tampilkan_tabel_langganan(layanan)
    id_target = input("\nMasukkan ID Langganan yang ingin dihapus: ")

    if layanan.hapus_langganan(id_target):
        print("\n[Sukses] Data langganan telah dihapus.")
    else:
        print("\n[Info] ID langganan tidak ditemukan.")


def jalankan_aplikasi() -> None:
    """Titik masuk utama program untuk menjalankan siklus interaksi CLI."""
    repositori = RepositoriJson()
    layanan = LayananPelacak(repositori)

    while True:
        tampilkan_menu_utama()
        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            alur_tambah_langganan(layanan)
        elif pilihan == "2":
            tampilkan_tabel_langganan(layanan)
        elif pilihan == "3":
            alur_perbarui_tanggal(layanan)
        elif pilihan == "4":
            alur_hapus_langganan(layanan)
        elif pilihan == "5":
            print("\nTerima kasih telah menggunakan SubTrack CLI.")
            break
        else:
            print("\n[Peringatan] Pilihan tidak valid. Silakan pilih angka 1 hingga 5.")


if __name__ == "__main__":
    jalankan_aplikasi()