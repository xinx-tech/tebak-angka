# Game__Tebak_Angka
## PENDAHULUAN

Game Tebak Angka merupakan program sederhana berbasis Python yang dirancang sebagai permainan menebak angka rahasia yang ditentukan secara acak oleh komputer.

Pemain diminta menebak angka dalam rentang 1 hingga 100 dengan jumlah percobaan terbatas. Program akan memberikan petunjuk apakah angka yang dimasukkan terlalu besar atau terlalu kecil hingga pemain berhasil menebak angka dengan benar atau kehabisan kesempatan.

Program ini dibuat untuk menerapkan dasar pemrograman Python seperti variabel, input, percabangan, perulangan, fungsi, dan pengolahan data.

## FITUR UTAMA

Berikut adalah fitur utama yang terdapat dalam program Game Tebak Angka:

Angka Acak: Komputer menentukan angka rahasia secara acak.

Rentang Angka: Pemain menebak angka dari 1 sampai 100.

Kesempatan Terbatas: Pemain diberikan jumlah percobaan tertentu.

Petunjuk Tebakan: Program memberikan informasi apakah tebakan terlalu besar atau terlalu kecil.

Hasil Permainan: Program menampilkan hasil ketika pemain berhasil menebak angka atau kehabisan kesempatan.

## PANDUAN INSTALASI

Untuk menjalankan program Game Tebak Angka, ikuti langkah-langkah berikut:

Langkah 1: Instal Python

Pastikan Python sudah terinstal di komputer.

Langkah 2: Download Repository

Buka terminal atau Command Prompt, kemudian masukkan perintah:

git clone https://github.com/xinx-tech/tebak-angka.git

Langkah 3: Masuk ke Folder Repository

Masukkan perintah:

cd tebak-angka

Langkah 4: Buka Visual Studio Code

Buka folder proyek yang sudah diunduh menggunakan Visual Studio Code.

Langkah 5: Persiapkan Program

Pastikan seluruh file program tersedia di dalam folder proyek.

## PANDUAN MENJALANKAN PROGRAM
Berikut langkah-langkah menjalankan Game Tebak Angka:
1. Pastikan Python sudah terinstal.
2. Buka folder proyek Game Tebak Angka.
3. Buka file program Python utama (merging) menggunakan Visual Studio Code.
4. Buka terminal pada folder proyek.
5. Klik tombol Run di Visual Studio Code

## Dokumentasi Teknis

### Flowchart

```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan Menu Utama]
    B --> C{Pilihan Menu}

    C -->|1. Mulai Game| D[Buat angka rahasia 1-100]
    C -->|2. Cara Bermain| E[Tampilkan aturan permainan]
    C -->|3. Keluar| Z([Selesai])
    C -->|Pilihan tidak valid| B

    E --> B

    D --> F[Atur percobaan = 0 dan maksimal = 7]
    F --> G[Masukkan angka tebakan]
    G --> H{Input valid?}

    H -->|Tidak| I[Tampilkan pesan kesalahan]
    I --> G

    H -->|Ya| J[Tambah jumlah percobaan]
    J --> K{Bandingkan tebakan dengan angka rahasia}

    K -->|Benar| L[Hitung skor]
    L --> M[Tampilkan hasil dan skor]

    K -->|Terlalu kecil| N[Tampilkan petunjuk terlalu kecil]
    K -->|Terlalu besar| O[Tampilkan petunjuk terlalu besar]

    N --> P{Percobaan masih tersisa?}
    O --> P

    P -->|Ya| G
    P -->|Tidak| Q[Tampilkan angka rahasia dan skor 0]

    M --> R{Mau bermain lagi?}
    Q --> R

    R -->|Ya| B
    R -->|Tidak| Z
```

## Penjelasan flowchart
Berikut penjelasan alur kerja program berdasarkan flowchart di atas.

1. Mulai dan menampilkan menu utama

Program dimulai dengan menampilkan menu utama yang terdiri dari tiga pilihan:
- Mulai Game.
- Cara Bermain.
- Keluar.
Pengguna memilih salah satu menu yang tersedia.

2. Memproses pilihan menu

Program memeriksa pilihan pengguna.
- Jika memilih angka 1, program memulai permainan.
- Jika memilih angka 2, program menampilkan aturan permainan.
- Jika memilih angka 3, program mengakhiri permainan.
- Jika pilihan tidak sesuai, program menampilkan menu utama kembali.
3. Membuat angka rahasia

Ketika permainan dimulai, komputer menghasilkan sebuah angka rahasia secara acak menggunakan fungsi random.randint(1, 100). Angka tersebut berada dalam rentang 1 sampai 100.

4. Mengatur jumlah percobaan

Program mengatur jumlah percobaan awal menjadi 0 dengan batas maksimal sebanyak 7 kali. Setelah itu, pemain diminta memasukkan angka tebakan.

5. Memeriksa validitas input

Program memeriksa apakah masukan pemain berupa angka bulat dalam rentang 1–100.
- Jika input tidak valid, program menampilkan pesan kesalahan dan meminta pemain memasukkan angka kembali.
- Jika input valid, jumlah percobaan akan bertambah satu.
Input yang tidak valid tidak mengurangi kesempatan pemain.

6. Membandingkan angka tebakan

Program membandingkan angka yang dimasukkan pemain dengan angka rahasia.

Terdapat tiga kemungkinan:
- Benar: Tebakan sesuai dengan angka rahasia. Program menghitung skor dan menampilkan hasil permainan.
- Terlalu kecil: Angka tebakan lebih kecil daripada angka rahasia. Program memberikan petunjuk agar pemain menebak angka yang lebih besar.
- Terlalu besar: Angka tebakan lebih besar daripada angka rahasia. Program memberikan petunjuk agar pemain menebak angka yang lebih kecil.
7. Memeriksa sisa percobaan

Jika tebakan belum benar, program memeriksa apakah pemain masih memiliki kesempatan.
- Jika masih ada kesempatan, pemain diminta memasukkan tebakan kembali.
- Jika sudah mencapai 7 kali percobaan, program menampilkan angka rahasia dan memberikan skor 0.
8. Menghitung dan menampilkan skor

Jika pemain berhasil menebak angka dengan benar, program menghitung skor berdasarkan jumlah percobaan yang digunakan.

Rumus yang digunakan:
\[
\text{Skor}=(7-\text{Percobaan}+1)\times 10
\]

Semakin sedikit percobaan yang digunakan, semakin tinggi skor yang diperoleh.

9. Menanyakan apakah ingin bermain lagi

Setelah permainan selesai, program menanyakan apakah pemain ingin bermain lagi.
- Jika memilih y, program kembali ke menu utama.
- Jika memilih selain y, program menampilkan pesan terima kasih dan mengakhiri permainan.

## 6. DAFTAR KONTRIBUTOR

Berikut adalah anggota kelompok yang berkontribusi dalam
pembuatan dan pengembangan program Game Tebak Angka.

| No. | Nama Lengkap | NIM | Akun GitHub | Peran |
|---|---|---|---|---|
| 1 | Nesta Maldini Kaka Pirlo Ranti | 260211060091 | [xinx-tech](https://github.com/xinx-tech) | Project Maintainer |
| 2 | Reylan Rian Robertson Montolalu | 260211060094 | [Yyernair](https://github.com/Yyernair) | Contributor |
| 3 | Exel Christofel Damopoli | 260211060118 | [exelchristofeldamopoli-png](https://github.com/exelchristofeldamopoli-png) | Contributor |

### Pembagian Kontribusi

1. *Nesta Maldini Kaka Pirlo Ranti*
   - Sebagai Project Maintainer.
   - Mengelola repository utama.
   - Mengatur dan menggabungkan perubahan dari anggota kelompok.

2. *Reylan Rian Robertson Montolalu*
   - Sebagai Contributor.
   - Berkontribusi dalam penyusunan dokumentasi.
   - Melakukan commit perubahan README.md.

3. *Exel Christofel Damopoli*
   - Sebagai Contributor.
   - Berkontribusi dalam penyusunan dokumentasi.
   - Melakukan commit perubahan README.md.
