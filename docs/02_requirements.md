# Spesifikasi Kebutuhan Perangkat Lunak (*Software Requirements Specification*)
**Proyek:** SubTrack CLI (Aplikasi Pencatat & Pengelola Langganan Digital)

---

## 1. Gambaran Umum Sistem
**SubTrack CLI** adalah aplikasi berbasis *Command Line Interface* (CLI) yang dirancang untuk membantu pengguna mencatat layanan berlangganan digital, memantau jadwal perpanjangan otomatis, menghitung akumulasi biaya tahunan, serta menerima peringatan dini sebelum tanggal jatuh tempo.

---

## 2. Pengguna Sistem (*User Characteristics*)
* **Aktor Utama:** Pengguna (*User*) — individu yang memiliki satu atau lebih layanan berlangganan digital dan terbiasa menggunakan antarmuka terminal dasar.

---

## 3. Kebutuhan Fungsional (*Functional Requirements*)

| Kode | Nama Fitur | Deskripsi Kebutuhan |
| :--- | :--- | :--- |
| **FR-01** | **Tambah Langganan Baru** | Sistem harus memungkinkan pengguna menambahkan data langganan yang mencakup: nama layanan, nominal biaya, siklus tagihan (`monthly` atau `yearly`), dan tanggal tagihan berikutnya (`YYYY-MM-DD`). |
| **FR-02** | **Lihat Daftar & Ringkasan Biaya** | Sistem harus menampilkan seluruh daftar langganan dalam format tabel terminal yang diurutkan berdasarkan tanggal jatuh tempo terdekat. |
| **FR-03** | **Konversi & Kalkulasi Total Biaya** | Sistem harus mengonversi biaya bulanan menjadi tahunan ($\text{Biaya} \times 12$) serta menghitung total keseluruhan pengeluaran rutin per bulan dan per tahun. |
| **FR-04** | **Peringatan Jatuh Tempo (H-7)** | Sistem harus mendeteksi dan menandai secara otomatis setiap layanan yang memiliki sisa waktu jatuh tempo $\le 7$ hari dari tanggal sistem saat ini. |
| **FR-05** | **Perbarui Tanggal Tagihan** | Sistem harus memungkinkan pengguna memperbarui tanggal tagihan berikutnya ketika layanan telah diperpanjang atau dibayar. |
| **FR-06** | **Hapus Langganan** | Sistem harus memungkinkan pengguna menghapus data layanan yang sudah tidak dilanggani lagi dari daftar. |

---

## 4. Kebutuhan Non-Fungsional (*Non-Functional Requirements*)

| Kode | Kategori | Deskripsi Kebutuhan |
| :--- | :--- | :--- |
| **NFR-01** | **Persistensi Data** | Seluruh data langganan harus disimpan secara lokal dalam berkas berformat JSON (`subscriptions.json`) sehingga data tetap tersimpan meskipun aplikasi ditutup. |
| **NFR-02** | **Validasi Input & Keandalan** | Sistem harus menolak masukan nominal negatif, karakter non-numerik pada harga, maupun format tanggal yang tidak valid tanpa menyebabkan aplikasi berhenti paksa (*crash*). |
| **NFR-03** | **Kegunaan (*Usability*)** | Antarmuka CLI harus menyajikan informasi ringkasan dan tabel secara rapi, jelas, dan mudah dibaca pada layar terminal standar. |
| **NFR-04** | **Portabilitas & Luring** | Aplikasi harus dapat dijalankan secara luring (*offline*) tanpa ketergantungan koneksi internet maupun server basis data eksternal. |
| **NFR-05** | **Keterbacaan Kode (*Maintainability*)** | Kode sumber harus menerapkan prinsip *Clean Code* dengan pemisahan lapisan yang jelas antara model data, logika bisnis, penyimpanan berkas, dan antarmuka CLI. |

---

## 5. Batasan Sistem (*System Constraints*)
1. Aplikasi hanya mendukung penggunaan satu pengguna (*single-user*) pada penyimpanan lokal.
2. Tidak mencakup integrasi pembayaran otomatis maupun penarikan data langsung dari rekening bank atau penyedia layanan pihak ketiga.
