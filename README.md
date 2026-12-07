# Racing Car 2D Animation

## Deskripsi Project
Racing Car 2D Animation merupakan aplikasi animasi dua dimensi yang dibuat menggunakan bahasa pemrograman Python dan library Pygame. Project ini dibuat untuk memenuhi tugas Ujian Tengah Semester (UTS) mata kuliah Grafika Komputer.

Animasi ini menampilkan sebuah mobil balap yang bergerak dengan latar belakang pemandangan kota, jalan raya, taman, pepohonan, serta karakter anjing yang bergerak dan memantul secara kartun.

## Tujuan Project
1. Menerapkan konsep dasar grafika komputer dua dimensi.
2. Memahami penerapan transformasi objek 2D.
3. Membuat animasi menggunakan Python dan Pygame.
4. Memahami pergerakan objek, pengaturan frame, dan layering.

## Konsep Grafika Komputer yang Digunakan

1. **Sistem Koordinat 2D**  
   Digunakan untuk menentukan posisi objek pada sumbu X dan Y.

2. **Algoritma DDA (Digital Differential Analyzer)**  
   Digunakan untuk menggambar garis pada objek jalan.

3. **Algoritma Midpoint Circle**  
   Digunakan untuk menggambar lingkaran pada objek matahari.

4. **Transformasi Geometri 2D**
   - Translation: menggerakkan objek.
   - Rotation: memutar objek.
   - Scaling: mengubah ukuran objek.

5. **Animasi 2D**  
   Menggunakan pergerakan objek, frame, dan pengaturan FPS agar animasi berjalan secara berkelanjutan.

6. **Pemodelan dan Komposisi Objek 2D**  
   Menggabungkan gambar mobil, kota, anjing, jalan, pohon, dan objek pendukung lainnya.

7. **Layering (Z-Order)**  
   Mengatur urutan tampilan objek agar latar belakang, jalan, dan objek utama terlihat sesuai susunannya.

## Teknologi dan Library
- Python 3.10
- Pygame 2.6.1

## Struktur Folder

```text
RacingCar2D/
├── main.py
├── main_backup.py
├── README.md
├── requirements.txt
└── assets/
    ├── images/
    │   ├── mobil.png
    │   ├── kota.png
    │   └── anjing.png
    └── sounds/
```

## Cara Menjalankan Program

1. Pastikan Python sudah terinstal.
2. Instal library Pygame dengan perintah:

```bash
pip install pygame
```

3. Buka folder project menggunakan Thonny atau Visual Studio Code.
4. Jalankan file `main.py`.
5. Tekan tombol ESC untuk keluar dari aplikasi.

## Hasil Project
Aplikasi menampilkan animasi mobil balap 2D dengan latar belakang kota, jalan raya, taman, pepohonan, dan karakter anjing yang memiliki animasi gerakan.

## Identitas Project
- Mata Kuliah: Grafika Komputer
- Project: Racing Car 2D Animation
- Bahasa Pemrograman: Python
- Library: Pygame