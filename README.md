<<<<<<< HEAD
# NGSPAM - Unified NGL Link Spammer

## Apa Itu NGL?

NGL (disingkat dari "No Good Links" atau "Not Gonna Lie") adalah platform anonim yang memungkinkan pengguna untuk mengirim pertanyaan dan pesan secara anonim ke pengguna lain melalui tautan profil mereka. Pengguna dapat berbagi tautan NGL mereka di media sosial, dan siapa pun yang memiliki tautan tersebut dapat mengirimi mereka pesan anonim.

**NGSPAM** adalah alat yang dikembangkan untuk tujuan edukasi dan pengujian keamanan terhadap layanan NGL. Alat ini memungkinkan pengiriman pesan berulang-ulang ke profil NGL tertentu untuk menguji batas dan keamanan layanan.

> **CATATAN PENTING**: Alat ini hanya boleh digunakan untuk tujuan edukasi dan pengujian keamanan. Penyalahgunaan alat ini terhadap orang lain adalah ilegal dan tidak etis. Pengguna bertanggung jawab penuh atas penggunaan alat ini.

## Fitur

### Mode Dasar
- Pengiriman pesan berulang ke profil NGL target
- Pembatasan jumlah pengiriman untuk mencegah spam berlebihan
- Tampilan antarmuka yang menarik dengan warna
- Deteksi dan penanganan pembatasan kecepatan (rate limiting)

### Mode Lanjutan
- **Multithreading**: Dukungan untuk pengiriman pesan secara bersamaan menggunakan banyak thread
- **Wordlist Support**: Dukungan untuk menggunakan file berisi daftar pesan yang akan dikirim secara acak
- **Proxy Support**: Dukungan untuk menggunakan daftar proxy untuk menghindari pemblokiran
- **User Agent Randomizer**: Mengubah-ubah user agent secara acak untuk menghindari deteksi
- **Command-line Interface**: Dukungan untuk argumen baris perintah untuk konfigurasi cepat
- **Delay yang dapat dikonfigurasi**: Dukungan untuk delay variabel antar pengiriman
- **Antarmuka Interaktif**: Tampilan yang informatif dengan detail statistik
- **Rate Limiting Handling**: Penanganan pembatasan kecepatan secara otomatis
- **Header Dinamis**: Update otomatis header permintaan

### Keunggulan Versi Unified
- **Satu file utama**: Semua fungsionalitas tergabung dalam satu file `ngl_unified.py`
- **Pemilihan mode**: Pilih antara mode dasar atau mode lanjutan saat menjalankan program
- **Keamanan**: Semua validasi parameter dan penanganan error tetap terjaga
- **Efisiensi**: Struktur proyek yang lebih ringkas dan mudah dikelola

## Instalasi

### Prasyarat
- Python 3.6 atau lebih tinggi
- pip (Python package installer)

### Langkah-langkah Instalasi

1. **Clone atau download repositori ini**:
   ```bash
   git clone https://github.com/reno-rendo/nglspam-advence.git
   cd ngl
   ```

2. **Install dependensi**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Atau instal satu per satu**:
   ```bash
   pip install requests pyfiglet colorama
   ```

## Cara Menjalankan

### Menu Utama
Jalankan file `run_ngl.bat` untuk membuka menu pilihan mode.

### Mode Dasar
1. Jalankan dengan perintah:
   ```bash
   python ngl_unified.py
   ```
   Pilih opsi "1. Basic Mode (original)" ketika diminta memilih mode.
2. Ikuti instruksi di layar:
   - Masukkan username target dari profil NGL
   - Masukkan pesan yang ingin dikirim
   - Tentukan jumlah maksimal pengiriman
   - Atur delay antar pengiriman
   - Konfirmasi pengiriman

### Mode Lanjutan
#### 1. Menggunakan antarmuka interaktif:
   ```bash
   python ngl_unified.py
   ```
   Pilih opsi "2. Advanced Mode (with all features)" ketika diminta memilih mode.

#### 2. Menggunakan argumen baris perintah:

   **Contoh penggunaan dasar**:
   ```bash
   python ngl_unified.py -u target_username -m "pesan yang dikirim"
   ```

   **Contoh dengan wordlist**:
   ```bash
   python ngl_unified.py -u target_username -mw "wordlist.txt"
   ```

   **Contoh dengan proxy**:
   ```bash
   python ngl_unified.py -u target_username -m "pesan" -p "proxylist.txt"
   ```

   **Contoh dengan multithreading**:
   ```bash
   python ngl_unified.py -u target_username -m "pesan" -t 5 -a 1000 -d 0.5
   ```

   **Parameter lengkap**:
   - `-u`, `--username`: Username target NGL
   - `-m`, `--message`: Pesan yang akan dikirim
   - `-mw`, `--wordlist`: File berisi daftar pesan acak
   - `-p`, `--proxy`: File berisi daftar proxy
   - `-t`, `--threads`: Jumlah thread untuk multithreading (maksimal 10)
   - `-a`, `--attempts`: Jumlah maksimal percobaan
   - `-d`, `--delay`: Delay antar pengiriman dalam detik

## File Konfigurasi

### wordlist.txt
File ini berisi daftar pesan yang akan dikirim secara acak. Setiap baris dianggap sebagai pesan terpisah.

### proxylist.txt
File ini berisi daftar proxy dalam format `IP:port`, satu per baris. Gunakan untuk menghindari pemblokiran IP.

## Struktur Proyek

Proyek ini terdiri dari beberapa file penting:

- `ngl_unified.py`: File utama yang menyatukan semua fungsionalitas
- `startup.py`: File utilitas untuk kompatibilitas Windows
- `run_ngl.bat`: File eksekusi dengan pemilihan mode
- `setup.bat`: File setup untuk instalasi dependensi
- `README.md`: Dokumentasi proyek
- `requirements.txt`: Daftar dependensi Python
- `wordlist.txt`: File contoh untuk daftar pesan acak
- `proxylist.txt`: File contoh untuk daftar proxy

## Peringatan dan Tanggung Jawab

> **PERINGATAN**: Penggunaan alat ini untuk menyakiti, mengganggu, atau melakukan tindakan ilegal terhadap orang lain sangat tidak dianjurkan dan mungkin melanggar hukum.

Pengembang tidak bertanggung jawab atas penyalahgunaan alat ini. Gunakan secara bijak dan hanya untuk tujuan edukasi dan pengujian keamanan.

## Kontribusi

Jika Anda ingin berkontribusi pada proyek ini, silakan buat pull request dengan perubahan yang ingin Anda tambahkan. Pastikan kode Anda mengikuti praktik terbaik dan menambahkan fungsi yang bermanfaat.

## Lisensi

Proyek ini disediakan sebagai alat edukasi. Gunakan secara bertanggung jawab.
=======
# nglspam-advence
>>>>>>> f311f5615ff77e4c331d72c53f3bf15d29a10d4f
