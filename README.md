# Praktikum Sistem Operasi: Container dan LLM

## Identitas
- Nama: Dea Ayu Alleyvani
- NIM: 260202995
- Mata Kuliah: Sistem Operasi
- Program Studi: Informatika

## Deskripsi Proyek
Proyek ini membahas penggunaan Docker sebagai teknologi container untuk menjalankan aplikasi dan Large Language Model (LLM).

## Tujuan
1. Memahami konsep container dan cgroups.
2. Mengamati pengaruh pembatasan CPU dan memori.
3. Mengukur performa model LLM menggunakan Ollama.
4. Membandingkan container dengan virtual machine.

## File Proyek
- `Dockerfile`: konfigurasi container.
- `sibuk.py`: program pengujian beban.
- `ukur.py`: program pengukuran performa LLM.
- `spesifikasi.txt`: spesifikasi perangkat keras dan perangkat lunak.
- `hasil.csv`: hasil pengukuran eksperimen.

## Spesifikasi Sistem
- Prosesor: Intel Core i3-12100 Generasi ke-12
- Jumlah CPU logis: 8
- RAM: 3.7 GiB
- Swap: 1.0 GiB
- Docker: 29.10.1
- Sistem operasi: Ubuntu WSL2

## Status Eksperimen
Pengujian container dan model Ollama dilakukan menggunakan Docker. Hasil pengukuran akan dicatat dalam `hasil.csv`.
