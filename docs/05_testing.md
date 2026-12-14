# Dokumentasi Pengujian Perangkat Lunak (*Software Testing*)

**Nama Aplikasi:** SubTrack CLI (*Aplikasi Pencatat & Pengelola Langganan Digital*)
**Metodologi Pengujian:** Pengujian Berlapis (*White-Box Unit Testing* & *Black-Box CLI Testing*)
**Kerangka Kerja Uji:** Python `unittest` (Standar Pustaka)

---

## 1. Strategi & Ruang Lingkup Pengujian

Untuk memastikan aplikasi berjalan akurat, tangguh (*robust*), serta memenuhi seluruh spesifikasi pada dokumen `requirement.md` dan `design.md`, pengujian dibagi menjadi dua pendekatan:

1. **White-Box Testing (`tests/test_layanan_pelacak.py`):**
   * **Target:** Lapisan Model (`Langganan`) dan Lapisan Logika Bisnis (`LayananPelacak`).
   * **Tujuan:** Memverifikasi kebenaran struktur internal kode, alur percabangan logika (*branch coverage*), keakuratan rumus konversi biaya tahunan, deteksi peringatan jatuh tempo $\text{H}-7$, serta pelemparan pengecualian (`ValueError`) saat menerima data tidak valid.
2. **Black-Box Testing (`tests/test_blackbox_cli.py`):**
   * **Target:** Lapisan Presentasi Antarmuka Terminal (`main.py`).
   * **Tujuan:** Menguji aplikasi dari sudut pandang pengguna akhir tanpa melihat struktur internal kode. Pengujian berfokus pada simulasi masukan pengguna (*standard input*) dan verifikasi kesesuaian keluaran teks di layar terminal (*standard output*).

---

## 2. Skenario & Hasil *White-Box Testing* (Unit Test)

| ID Uji | Nama Fungsi Uji | Skenario Pengujian | Input Uji | Hasil yang Diharapkan | Hasil Aktual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **WB-01** | `test_konversi_biaya_bulanan_ke_tahunan` | Menguji rumus konversi siklus bulanan ($\text{harga} \times 12$) | `harga = 50000`, `siklus = "bulanan"` | Mengembalikan nilai `600000.0` | Mengembalikan `600000.0` | **PASS** |
| **WB-02** | `test_deteksi_peringatan_jatuh_tempo_h7` | Menguji penyaringan layanan jatuh tempo dalam rentang $0 \le \text{hari} \le 7$ | Layanan A ($\text{H}+5$), Layanan B ($\text{H}+20$) | Hanya Layanan A yang masuk ke daftar peringatan $\text{H}-7$ | Daftar peringatan hanya berisi Layanan A (`Netflix`) | **PASS** |
| **WB-03** | `test_tolak_harga_negatif` | Menguji validasi batas harga minimal ($> 0$) | `harga = -10000` | Sistem melempar eksepsi `ValueError` | `ValueError` berhasil dilempar | **PASS** |
| **WB-04** | `test_tolak_format_tanggal_salah` | Menguji penguraian format tanggal standar ISO `YYYY-MM-DD` | `tanggal = "31-12-2026"` | Sistem melempar eksepsi `ValueError` | `ValueError` berhasil dilempar | **PASS** |

---

## 3. Skenario & Hasil *Black-Box Testing* (CLI System Test)

| ID Uji | Nama Kasus Uji | Skenario Interaksi Pengguna | Masukan (*Input*) | Keluaran yang Diharapkan (*Expected Output*) | Keluaran Aktual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **BB-01** | `test_bb01_tambah_dan_lihat_langganan_valid` | Menambah langganan valid ($\text{H}+3$) lalu membuka tabel ringkasan | Menu `1` $\rightarrow$ `Netflix Premium`, `186000`, `bulanan`, `H+3` $\rightarrow$ Menu `2` | Pesan sukses tampil, status ditandai `SEGERA (H-7)`, dan total tahunan `Rp 2.232.000` | Sesuai dengan keluaran yang diharapkan | **PASS** |
| **BB-02** | `test_bb02_validasi_nominal_negatif` | Memasukkan biaya bernilai negatif pada menu tambah data | Menu `1` $\rightarrow$ `Spotify`, `-50000`, `bulanan`, `2026-12-25` | Sistem tidak *crash* dan menampilkan `[Gagal] Nominal harga harus lebih besar dari 0.` | Pesan galat ramah tampil tanpa menghentikan aplikasi | **PASS** |
| **BB-03** | `test_bb03_validasi_nominal_non_angka` | Memasukkan teks huruf pada kolom nominal biaya | Menu `1` $\rightarrow$ `Spotify`, `lima puluh ribu` | Sistem menangkap kesalahan konversi angka dan menampilkan `[Gagal]` | Pesan `[Gagal]` tampil dan aplikasi kembali ke menu utama | **PASS** |
| **BB-04** | `test_bb04_validasi_format_tanggal_tidak_valid` | Memasukkan format tanggal terbalik (`DD-MM-YYYY`) | Menu `1` $\rightarrow$ `iCloud+`, `15000`, `bulanan`, `25-12-2026` | Sistem menolak dan mencetak `[Gagal] Format tanggal tidak valid. Gunakan YYYY-MM-DD.` | Pesan galat format tanggal tampil dengan tepat | **PASS** |
| **BB-05** | `test_bb05_pilihan_menu_di_luar_jangkauan` | Memilih angka atau huruf di luar opsi menu `1`–`5` | Menu `9` dan `abc` | Sistem mencetak `[Peringatan] Pilihan tidak valid. Silakan pilih angka 1 hingga 5.` | Peringatan tampil dan menu utama ditampilkan ulang | **PASS** |
| **BB-06** | `test_bb06_perbarui_tanggal_id_tidak_ditemukan` | Memperbarui jadwal tagihan dengan ID yang tidak terdaftar | Menu `3` $\rightarrow$ `sub-999999`, `2027-01-15` | Sistem mencetak `[Info] ID langganan tidak ditemukan.` | Informasi ID tidak ditemukan tampil dengan benar | **PASS** |
| **BB-07** | `test_bb07_hapus_id_tidak_ditemukan` | Menghapus layanan menggunakan ID yang tidak ada | Menu `4` $\rightarrow$ `sub-000000` | Sistem mencetak `[Info] ID langganan tidak ditemukan.` | Informasi ID tidak ditemukan tampil dengan benar | **PASS** |

---

## 4. Cara Menjalankan Pengujian Otomatis

Seluruh rangkaian pengujian menggunakan berkas JSON sementara (`tempfile`) sehingga tidak mengganggu maupun menghapus data pengguna asli pada berkas `langganan.json`.

1. Buka terminal dan arahkan ke direktori utama proyek:
   ```bash
   cd subtrack_cli
   ```
2. Jalankan seluruh skrip *White-Box* dan *Black-Box Testing* secara bersamaan:
   ```bash
   python -m unittest discover -s tests -v
   ```
3. **Ringkasan Eksekusi:**
   * Total Kasus Uji: **11 Skenario** ($4$ *White-Box* + $7$ *Black-Box*)
   * Tingkat Keberhasilan: **100% (`Ran 11 tests ... OK`)**

---

## 5. Kesimpulan Pengujian

Berdasarkan hasil eksekusi seluruh skenario uji di atas, aplikasi **SubTrack CLI** telah lulus verifikasi fungsional maupun non-fungsional. Seluruh perhitungan finansial berjalan akurat, peringatan jatuh tempo $\text{H}-7$ terdeteksi tepat waktu, dan mekanisme validasi masukan mampu mencegah aplikasi berhenti paksa (*crash*) akibat kesalahan ketik pengguna.