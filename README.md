# Project 01 - AI Quote Generator

## Deskripsi

AI Quote Generator adalah aplikasi web sederhana yang dibuat menggunakan **Python**, **Streamlit**, dan **Google Gemini AI**. Aplikasi ini dapat menghasilkan quote inspiratif berdasarkan topik yang dimasukkan oleh pengguna.

Project ini merupakan project pertama dalam e-book **50 Project AI Coding untuk Portofolio Programmer** dan bertujuan memperkenalkan cara mengintegrasikan aplikasi Python dengan Large Language Model (LLM) menggunakan Google Gemini AI.

---

## Tujuan Project

- Memahami dasar integrasi Google Gemini AI.
- Mempelajari penggunaan Streamlit untuk membuat aplikasi web sederhana.
- Mengenal penggunaan file `.env` untuk menyimpan API Key.
- Membuat aplikasi AI pertama yang siap dijadikan portofolio.

---

## Fitur

- Generate quote menggunakan Google Gemini AI.
- Input topik sesuai keinginan pengguna.
- Pilihan kategori quote.
- Tampilan sederhana dan mudah digunakan.
- Hasil quote langsung ditampilkan pada halaman aplikasi.

---

## Teknologi yang Digunakan

- Python 3.13+
- Streamlit
- Google GenAI SDK
- python-dotenv

---

## Struktur Folder

```
project_01_ai_quote_generator/
│
├── app.py
├── README.md
└── assets/
```

---

## Cara Menjalankan

Pastikan seluruh langkah pada bagian **Persiapan Lingkungan Pengembangan** di e-book telah dilakukan.

Masuk ke folder project.

```bash
cd project_01_ai_quote_generator
```

Kemudian jalankan aplikasi.

```bash
streamlit run app.py
```

Browser akan otomatis membuka aplikasi pada alamat:

```
http://localhost:8501
```

---

## Cara Menggunakan

1. Jalankan aplikasi menggunakan Streamlit.
2. Masukkan topik quote yang diinginkan.
3. Pilih kategori quote.
4. Klik tombol **Generate Quote**.
5. Tunggu beberapa detik hingga AI menghasilkan quote.
6. Quote akan ditampilkan pada halaman aplikasi.

---

## Hasil Akhir

Setelah project berhasil dijalankan, aplikasi mampu menghasilkan quote inspiratif secara otomatis menggunakan Google Gemini AI berdasarkan topik yang dimasukkan oleh pengguna.

---

## Skill yang Dipelajari

Melalui project ini Anda akan mempelajari:

- Dasar penggunaan Streamlit.
- Integrasi Google Gemini AI.
- Prompt Engineering dasar.
- Penggunaan Environment Variable (`.env`).
- Menampilkan hasil AI pada aplikasi web.

---

## Challenge

Setelah project selesai, cobalah mengembangkan aplikasi dengan menambahkan fitur berikut.

- Menyalin quote ke clipboard.
- Download quote dalam format TXT.
- Download quote dalam format PDF.
- Riwayat quote yang pernah dibuat.
- Pilihan model Gemini.
- Dark Mode.

---

## Pembelajaran

Project ini dirancang untuk membantu Anda memahami alur dasar pembuatan aplikasi AI, mulai dari menerima input pengguna, mengirim prompt ke Google Gemini AI, hingga menampilkan hasilnya melalui antarmuka web menggunakan Streamlit.

Konsep yang dipelajari pada project ini akan digunakan kembali pada project-project berikutnya di dalam e-book.

---

## Lisensi

Project ini dibuat sebagai materi pembelajaran pada e-book **50 Project AI Coding untuk Portofolio Programmer**.

Silakan gunakan, pelajari, dan kembangkan project ini untuk kebutuhan belajar maupun portofolio pribadi.
