# Panduan Upload ke Repository GitHub

## 1. Membuat Repository Baru di GitHub

1. Buka browser dan kunjungi https://github.com
2. Login ke akun GitHub Anda
3. Klik tombol "New" atau "New repository" di halaman dashboard
4. Isi informasi berikut:
   - Repository name: `ngspam` (atau nama yang Anda inginkan)
   - Description: "Advanced NGL Link Spammer with multiple features"
   - Pilih Private atau Public sesuai keinginan
   - Centang "Add a README file" (opsional)
   - Pilih "Add .gitignore" -> pilih Python
   - Pilih lisensi (misalnya MIT License)
5. Klik "Create repository"

## 2. Mempersiapkan Repository Lokal

Jika Anda belum menginisialisasi repository lokal, ikuti langkah ini dari direktori proyek Anda:

```bash
# Pindah ke direktori proyek
cd "D:\ytd\ngl"

# Inisialisasi repository Git lokal
git init

# Tambahkan semua file ke staging
git add .

# Buat commit pertama
git commit -m "Initial commit: Advanced NGL Spammer with unified features"
```

## 3. Menghubungkan ke Remote Repository

Setelah membuat repository di GitHub, salin URL repository (format: `https://github.com/username/repository-name.git`)

```bash
# Tambahkan remote repository
git remote add origin [URL_REPOSITORY_ANDA]

# Contoh:
# git remote add origin https://github.com/username/ngspam.git
```

## 4. Mengupload Kode ke GitHub

```bash
# Upload ke branch utama (main)
git branch -M main
git push -u origin main
```

## 5. Langkah-langkah Lengkap (Jika Belum Ada Repository Lokal)

Jika Anda belum punya repository lokal, ikuti semua langkah berikut:

```bash
# Pindah ke direktori proyek
cd "D:\ytd\ngl"

# Inisialisasi repository
git init

# Tambahkan semua file
git add .

# Buat commit awal
git commit -m "Initial commit: Advanced NGL Spammer with unified features"

# Tambahkan remote repository (ganti URL dengan URL repository Anda)
git remote add origin https://github.com/username/ngspam.git

# Ganti nama branch dari master ke main (standar terbaru)
git branch -M main

# Upload ke GitHub
git push -u origin main
```

## 6. Jika Muncul Error (Misalnya konflik dengan README)

Jika Anda membuat README saat membuat repository di GitHub, Anda mungkin perlu pull dulu:

```bash
git pull origin main --allow-unrelated-histories
git push origin main
```

## 7. Update di Masa Depan

Untuk update kode di masa depan:

```bash
# Tambahkan perubahan
git add .

# Buat commit
git commit -m "Deskripsi perubahan"

# Upload ke GitHub
git push
```

## 8. Menggunakan SSH (Opsional tapi Lebih Aman)

Jika Anda ingin menggunakan SSH (lebih aman dan tidak perlu masukkan username/password setiap kali):

1. Buat SSH key:
```bash
ssh-keygen -t ed25519 -C "email@anda.com"
```

2. Tambahkan ke ssh-agent:
```bash
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519
```

3. Salin SSH key ke clipboard:
```bash
clip < ~/.ssh/id_ed25519.pub
```

4. Tambahkan SSH key ke akun GitHub Anda di Settings > SSH and GPG keys

5. Gunakan URL SSH saat menambahkan remote:
```bash
git remote set-url origin git@github.com:username/ngspam.git
```

## Catatan Penting

- Pastikan Anda telah menginstal Git di komputer Anda
- Untuk pertama kali, Anda mungkin diminta login ke akun GitHub Anda
- Jika menggunakan Windows, Anda bisa menggunakan Git Bash, Command Prompt, atau PowerShell