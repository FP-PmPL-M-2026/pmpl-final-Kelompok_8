 .d8888b.  888     888 888888b.                            
d88P  Y88b 888     888 888  "88b                           
Y88b.      888     888 888  .88P                           
 "Y888b.   888     888 8888888K.                           
    "Y88b. 888     888 888  "Y88b                          
      "888 888     888 888    888                          
Y88b  d88P Y88b. .d88P 888   d88P                          
 "Y8888P"   "Y88888P"  8888888P"                           
                                                           
                                                           
                                                           
88888888888 8888888b.         d8888  .d8888b.  888    d8P  
    888     888   Y88b       d88888 d88P  Y88b 888   d8P   
    888     888    888      d88P888 888    888 888  d8P    
    888     888   d88P     d88P 888 888        888d88K     
    888     8888888P"     d88P  888 888        8888888b    
    888     888 T88b     d88P   888 888    888 888  Y88b   
    888     888  T88b   d8888888888 Y88b  d88P 888   Y88b  
    888     888   T88b d88P     888  "Y8888P"  888    Y88b 
                                                           

|------------------------------------------------------------------------------------------------------|

Aplikasi berbasis Command Line Interface (CLI) untuk mencatat, memantau, dan menghitung estimasi pengeluaran layanan berlangganan digital secara tahunan dengan peringatan otomatis H-7 sebelum jatuh tempo.

## Struktur Direktori

```text
subtrack_cli/
├── main.py                        # Lapisan Presentasi (Menu & Tabel CLI)
├── models/
│   └── langganan.py               # Lapisan Model (Entitas Langganan)
├── services/
│   └── layanan_pelacak.py         # Lapisan Logika Bisnis (Kalkulasi & Validasi)
├── repositories/
│   └── repositori_json.py         # Lapisan Akses Data (Baca/Tulis JSON)
└── tests/
    └── test_layanan_pelacak.py    # Unit Testing
```

## Cara Menjalankan

1. Masuk ke direktori proyek:
   ```bash
   cd subtrack_cli
   ```
2. Jalankan aplikasi utama:
   ```bash
   python main.py
   ```
3. Jalankan pengujian unit (*unit testing*):
   ```bash
   python -m unittest discover -s tests -v
   ```
