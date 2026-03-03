# Panduan Clone dan Push ke Repository Masing-Masing

## 1️⃣ Siapkan Folder Kosong

Buat folder baru dengan nama bebas, lalu masuk ke folder tersebut melalui terminal.

Contoh:

```sh
cd nama_direktori
```

---

## 2️⃣ Clone Project

Untuk menyalin project dari repository sumber, jalankan perintah berikut:

```sh
git clone https://github.com/Codex2142/Praktikum-DKA.git
```

Setelah selesai, masuk ke folder project:

```sh
cd Praktikum-DKA
```

---

## 3️⃣ Cek Remote Repository

Periksa remote yang masih terhubung dengan perintah:

```sh
git remote -v
```

Contoh hasil yang muncul:

```sh
origin  https://github.com/Codex2142/Praktikum-DKA.git (fetch)
origin  https://github.com/Codex2142/Praktikum-DKA.git (push)
```

Artinya project masih terhubung ke repository sumber.

---

## 4️⃣ Buat Repository Baru di GitHub

Buat repository baru di akun GitHub masing-masing.

Contoh tampilan saat membuat repository baru:

![Membuat Repository](assets/img/new-repo.png)

> Pastikan repository dibuat kosong (tanpa README).

---

## 5️⃣ Ganti Remote ke Repository Milik Sendiri

Hapus remote lama:

```sh
git remote remove origin
```

Tambahkan remote baru sesuai repository yang sudah dibuat:

```sh
git remote add origin https://github.com/{namaAkun}/{namaRepo}.git
```

Contoh:

```sh
git remote add origin https://github.com/username/Praktikum-DKA.git
```

Cek kembali apakah sudah berhasil:

```sh
git remote -v
```

Sekarang `origin` harus mengarah ke repository milik Anda.

---

## 6️⃣ Push ke Repository Masing-Masing

Upload project ke repository baru dengan perintah:

```sh
git push origin master
```

Jika branch utama bernama `main`, gunakan:

```sh
git push origin main
```

---

## 7️⃣ Cara Push Progress Secara Berkala

Setiap kali menyelesaikan progress, lakukan langkah berikut:

### a. Tambahkan semua perubahan

```sh
git add .
```

### b. Buat commit dengan pesan yang jelas

```sh
git commit -m "Deskripsi progress yang telah dikerjakan"
```

### c. Push ke GitHub

```sh
git push origin master
```

Atau jika menggunakan branch `main`:

```sh
git push origin main
```

Contoh proses push:

![Push Repository](assets/img/push-repo.png)

---
