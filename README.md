# Analisis Data Calon TNI

Repositori ini berisi program Python untuk mengolah data calon TNI berdasarkan tinggi badan.

## File yang Disertakan
- **`calon_tni.csv`** → berisi data nama, alamat, dan tinggi badan setiap calon.
- **`olah_tni.py`** → berisi kode Python untuk membaca data dari CSV, melakukan analisis statistik, dan menampilkan hasilnya.

## Analisis yang Dilakukan
Program menampilkan hasil analisis sebagai berikut:
1. Daftar lengkap data calon TNI
2. Statistik dasar tinggi badan (mean, median, min, max, dan lainnya)
3. Daftar calon dengan tinggi di atas rata-rata
4. Urutan calon dari tertinggi ke terendah
5. Penambahan kolom kategori tinggi badan:
   - **Tinggi** ≥ 176 cm  
   - **Sedang** ≥ 165 cm  
   - **Pendek** < 165 cm
6. Jumlah calon berdasarkan kategori tinggi badan
7. Statistik lanjutan (standar deviasi dan variansi)
8. Data calon dengan tinggi badan tertinggi

## Cara Menjalankan
1. Pastikan Python sudah terinstal.
2. Simpan file `calon_tni.csv` dan `olah_tni.py` dalam folder yang sama.
3. Jalankan perintah berikut di terminal:
   ```bash
   python olah_tni.py
