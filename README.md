# Campus Event Registration Platform

Ini adalah proyek Ujian Tengah Semester (UTS) untuk mata kuliah Interoperability. Proyek ini merupakan sebuah platform pendaftaran event sederhana yang dibangun menggunakan arsitektur REST API untuk menunjukkan interoperabilitas antara komponen frontend, backend, dan database.

## 🌟 Fitur Utama

- **Melihat Daftar Event**: Pengguna dapat melihat semua event yang tersedia di platform.
- **Pendaftaran Peserta**: Pengguna dapat dengan mudah mendaftarkan diri pada event yang diminati melalui form.
- **Manajemen Event (Admin)**: Fungsi CRUD (Create, Read, Update, Delete) penuh untuk data event, yang diproteksi dan hanya bisa diakses oleh admin.
- **Validasi Kuota**: Sistem secara otomatis akan menolak pendaftaran jika kuota event yang dituju sudah penuh.
- **Otentikasi Admin**: Endpoint khusus admin diamankan menggunakan otentikasi berbasis token JWT (JSON Web Token).
- **Dokumentasi API Otomatis**: Dokumentasi API yang interaktif dan mudah digunakan tersedia melalui Swagger UI.

## 🏗️ Arsitektur Sistem

- **Backend**: Dibangun menggunakan **FastAPI** (Python), sebuah framework modern yang cepat dan efisien untuk membangun REST API.
- **Database**: Menggunakan **MySQL** (dapat diadaptasi ke SQLite) sebagai sistem manajemen database relasional untuk menyimpan data event dan peserta.
- **Frontend**: Sebuah halaman **HTML** sederhana dengan **JavaScript (Fetch API)** untuk berinteraksi secara dinamis dengan backend API.
- **Komunikasi**: Pertukaran data antara frontend dan backend menggunakan format **JSON**.

---

## 🚀 Cara Menjalankan Aplikasi

Ikuti langkah-langkah berikut untuk menjalankan proyek ini di lingkungan lokal Anda.

### 1. Prasyarat

- Python 3.8+
- Server Database MySQL
- Git

### 2. Setup Database

1.  Buka _client_ MySQL Anda (misalnya, MySQL Workbench, DBeaver, atau terminal).
2.  Jalankan seluruh perintah yang ada di dalam file `create_db.sql`. Skrip ini akan membuat database `campus_events`, tabel `events` dan `participants`, serta mengisi beberapa data awal.
3.  Buka file `backend/database.py` dan sesuaikan string koneksi `SQLALCHEMY_DATABASE_URL` dengan konfigurasi MySQL Anda (user, password, host).

### 3. Setup Backend```bash

# 1. Clone repository ini (jika belum)

git clone https://github.com/DanielWidhi/interoperability-final-gede-daniel-widhi-anantha.git
cd interoperability-final-gede-daniel-widhi-anantha

# 2. Masuk ke direktori backend

cd backend

# 3. Buat dan aktifkan virtual environment

python -m venv venv

# Untuk Windows:

venv\Scripts\activate

# Untuk MacOS/Linux:

source venv/bin/activate

# 4. Install semua library yang dibutuhkan

pip install -r requirements.txt

# 5. Jalankan server API

uvicorn main:app --reload

```
Server API akan berjalan di alamat `http://127.0.0.1:8000`.

### 4. Menjalankan Frontend
Cukup buka file `frontend/index.html` di browser web favorit Anda (misalnya dengan klik dua kali pada file tersebut).

---

## 📚 Daftar Endpoint API

Dokumentasi interaktif dapat diakses melalui **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)** setelah server backend berjalan.

### Endpoint Publik (Tidak Memerlukan Otentikasi)

-   **`GET /events`**: Mengambil daftar semua event yang tersedia.
-   **`POST /register`**: Mendaftarkan seorang peserta baru ke sebuah event.
-   **`GET /participants`**: Mengambil daftar semua peserta yang terdaftar di semua event.

### Endpoint Admin (Memerlukan Token Otorisasi)

-   **`POST /token`**: Login untuk mendapatkan token akses admin (`username: admin`, `password: admin123`).
-   **`POST /events`**: Membuat sebuah event baru.
-   **`PUT /events/{event_id}`**: Memperbarui data event yang sudah ada berdasarkan ID.
-   **`DELETE /events/{event_id}`**: Menghapus sebuah event berdasarkan ID.

---

## 📸 Screenshot Hasil Uji

Berikut adalah dokumentasi visual dari hasil pengujian setiap fungsionalitas utama API melalui Swagger UI.

### 1. Tampilan Utama Aplikasi (Frontend)
Tampilan antarmuka sederhana yang digunakan pengguna untuk melihat daftar event dan melakukan pendaftaran.
![Tampilan Utama](./image.png)

### 2. Melihat Semua Event (GET /events)
Hasil dari pemanggilan endpoint untuk mendapatkan semua data event yang ada di database.
![Melihat Semua Event](./get-event.png)

### 3. Menambah Event Baru (POST /events)
Contoh pengiriman data event baru oleh admin yang telah terotentikasi.
![Menambah Event Baru](./post-event.png)

### 4. Mengubah Data Event (PUT /events/{id})
Proses pembaruan informasi sebuah event yang sudah ada.
![Mengubah Data Event](./put-event.png)

### 5. Menghapus Event (DELETE /events/{id})
Eksekusi penghapusan sebuah data event dari database oleh admin.
![Menghapus Event](./delete-event.png)

### 6. Mendaftarkan Peserta Baru (POST /register)
Simulasi pendaftaran seorang peserta ke salah satu event yang tersedia.
![Mendaftarkan Peserta Baru](./post-register-partisipan.png)

### 7. Melihat Semua Peserta (GET /participants)
Hasil dari pemanggilan endpoint untuk melihat semua peserta yang terdaftar di semua event.
![Melihat Semua Peserta](./get-partisipan.png)

### 8. Melihat Detail Event dan Pesertanya
Tampilan detail dari sebuah event beserta daftar peserta yang telah mendaftar.
![Detail Event dan Peserta](./get-event-partisipan.png)
```
