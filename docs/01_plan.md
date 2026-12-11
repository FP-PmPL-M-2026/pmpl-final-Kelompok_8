# 01 - Project Planning - Subtrack

## 1. Latar Belakang & Masalah
Banyak pengguna layanan digital sering kehilangan kendali atas akumulasi biaya langganan tahunan dan kerap lupa tanggal perpanjangan otomatis. Untuk mengatasinya, dikembangkan SubTrack, aplikasi terminal ringan dan luring untuk melacak pengeluaran rutin serta memberi peringatan jatuh tempo secara cepat.

## 2. Tujuan Proyek
1. **Membangun Aplikasi Pencatat Langganan CLI:** Menyediakan alat bantu ringan berbasis terminal (SubTrack) untuk mengelola daftar layanan berlangganan dan menghitung estimasi pengeluaran rutin per tahun secara otomatis.
2. **Mencegah Tagihan Tak Terduga:** Menampilkan peringatan dini bagi layanan yang akan jatuh tempo.
3. **Menerapkan Tahapan SDLC:** Mendokumentasikan siklus pengembangan perangkat lunak secara sistematis mulai dari analisis kebutuhan, perancangan diagram UML, implementasi, hingga pengujian sistem.
4. **Mendemonstrasikan Praktik *Clean Code*:** Menghasilkan kode program modular dengan arsitektur berlapis (*Separation of Concerns*), penamaan yang deskriptif, dan cakupan *unit testing* yang terukur.

## 3. Metode SDLC
Pengembangan **SubTrack CLI** menggunakan metode (Waterfal). Metode ini dipilih karena kebutuhan fungsional dan non-fungsional aplikasi telah terdefinisi secara jelas sejak awal, memiliki ruang lingkup yang terukur, serta memungkinkan pendokumentasian artefak rekayasa perangkat lunak secara sistematis pada setiap fasenya:

1. **Analisis Kebutuhan (Requirement Analysis):** Mengidentifikasi masalah pengguna dan menyusun spesifikasi kebutuhan fungsional serta non-fungsional.
2. **Perancangan Sistem (System Design):** Merancang arsitektur modular berlapis (Layered Architecture), Use Case Diagram.
3. **Implementasi (Implementation):** Menerjemahkan rancangan ke dalam kode program berbasis Python yang terpisah antara lapisan data, logika bisnis, dan antarmuka CLI.
4. **Pengujian (Testing):** Memverifikasi keakuratan perhitungan dan ketahanan validasi input melalui *Unit Testing* dan *Black-Box Testing*.
5. **Penerapan & Pemeliharaan (Deployment & Maintenance):** Menyusun panduan penggunaan aplikasi dan memastikan struktur kode mudah dikembangkan di masa mendatang.

## 4. Anggota kelompok & tugas
| Nama | Tugas |
| :--- | :---: |
| Muhammad WIldan AL GHifari | plan, requirements, code, activity diagram |
| Billawal Raya Rabbani Arifin | plan, design, diagram use case, testing |

## 5. Rencana Jadwal Pengerjaan
| Tahap | Aktivitas | Hasil |
| :--- | :---: | :---: |
| Tahap 1 | Project Planning, Requirements, Use Case dan Activity Diagram | 01_plan.md, 02_requirements.md, 03-1_use_case, 03-2_activity |
| Tahap 2 | Design, Implementation | 04_design.md, src/... |
| Tahap 3 | software testing, fixing bug | 05_testing.md |
| Tahap 4 | Dokumentasi finalisasi and Presentasi | slide.pdf |
