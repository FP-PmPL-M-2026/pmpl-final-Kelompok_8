# System Design & Coding Spec — SubTrack CLI (Python)

## 1. Tujuan & Batasan Teknis
- **Aplikasi:** SubTrack CLI — aplikasi terminal luring (*offline*) untuk mencatat langganan digital, menghitung estimasi biaya bulanan/tahunan, dan memberi peringatan jatuh tempo H-7.
- **Tech Stack:** Python 3.10+ (hanya *standard library*: `dataclasses`, `datetime`, `json`, `pathlib`, `uuid`, `unittest`). Tanpa *third-party library* eksternal.
- **Gaya Kode:** *Clean Code*, *type hints* lengkap, pemisahan lapisan yang ketat (*Layered Architecture*). Lapisan `services` dan `repository` **dilarang** menggunakan `input()` atau `print()`.

---

## 2. Struktur Direktori Proyek
```text
subtract--cli/
├── main.py                       # Presentation Layer (CLI interaktif)
├── models/
│   └── __init__.py               # Domain Model (Subscription dataclass)
├── services/
│   ├── __init__.py
│   └── tracker_service.py        # Business Logic Layer
├── repository/
│   ├── __init__.py
│   └── json_repository.py        # Data Access Layer (JSON I/O)
├── data/
│   └── subscriptions.json        # Penyimpanan data lokal
├── tests/
│   ├── __init__.py
│   └── test_tracker_service.py   # Unit test (unittest)
└── design.md                     # Dokumen spesifikasi ini