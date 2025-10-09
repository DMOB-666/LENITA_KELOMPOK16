# 🛒 Program Keranjang Toko Retro

| Parameter | Nilai |
| :--- | :--- |
| **Bahasa** | Python |
| **Platform** | Konsol |
| **Status** | Konsep/Rancangan Tugas |
| **Mata Kuliah** | Praktik Pemrograman Dasar |
| **Modul** | Modul 4 (Fungsi & Method) |
| **Tipe Tugas** | Proyek Individu/Kelompok |
| **Watermark** | Kelompok XX |

---

## 📌 Deskripsi Proyek & Konteks Tugas

**Gagasan inti:** Proyek ini merealisasikan aplikasi konsol yang mensimulasikan proses belanja di **“Toko Retro”**. Pengguna dapat melihat katalog barang, menambahkan atau menghapus barang dari keranjang, dan melakukan *checkout* dengan diskon otomatis (**5%** untuk total belanja di atas **Rp300.000**).

**Konteks tugas:** Program ini dibuat untuk **Tugas Mata Kuliah Praktik Pemrograman Dasar – Modul 4 (Fungsi & Method)** dengan ketentuan:

* Menggunakan materi dari **Modul 1 s.d. 4**.
* Wajib mengandung **pengkondisian**, **perulangan**, **function**, dan **method**.
* Memiliki kombinasi **return type** (dengan parameter dan tanpa parameter) serta **non-return type** untuk function/method.
* **Tidak boleh** membuat program kalkulator, **tidak boleh sama** antar kelompok, dan **harus** menyertakan **watermark “Kelompok XX”** pada program.
* *Project* tugas diunggah ke **GitHub *repo* tiap anggota (total 4 *link*)** dan dicantumkan pada laporan di bagian bawah **Analisis Tugas**.

---

## ✅ Fitur Utama

Program Keranjang Toko Retro mencakup fungsionalitas:

* **Katalog Barang**: Menampilkan nama, harga, dan status stok (angka atau “Kosong”).
* **Keranjang Belanja**: Menambah dan menghapus barang dengan sinkronisasi stok dan total belanja.
* **Diskon Otomatis**: **5%** untuk total belanja **> Rp300.000**.
* **Struk *Checkout***: Menampilkan daftar barang, subtotal, diskon, dan total akhir.
* **Antarmuka Interaktif**: Menu berbasis teks dengan validasi dasar.

---

## 🧩 Kepatuhan terhadap Ketentuan Tugas (Analisis)

| Ketentuan | Implementasi di Program | Keterangan |
| :--- | :--- | :--- |
| **Pengkondisian** | `if ... elif ... else` pada menu, stok, validasi | Memilih aksi menu, memeriksa stok, dan validasi indeks |
| **Perulangan** | `while True` dan `for ... in ...` | Loop menu interaktif dan iterasi katalog/keranjang |
| **Function (return, berparameter)** | `hitung_diskon(total) -> float` | Mengembalikan nilai diskon 5% bila syarat terpenuhi |
| **Function (non-return)** | `tampilkan_barang() -> None` | Menampilkan katalog beserta harga dan status stok |
| **Method (return)** | `jumlah_barang(self) -> int` | Mengembalikan jumlah item pada keranjang |
| **Method (non-return)** | `tambah_barang`, `hapus_barang`, `checkout`, `tampilkan_isi` | Memodifikasi *state* dan menampilkan keluaran tanpa nilai kembali |
| Larangan kalkulator | **Dipenuhi** | Program bukan kalkulator |
| Watermark Kelompok XX | **Dipenuhi** | *Banner* ASCII *header* menyertakan teks “Kelompok 16” |

## 🛠 Struktur Program

* **Data inventaris**: $\mathbf{barang\_toko = [[nama:str, harga:int, stok:int], ...]}$
* **Function utilitas**:
    * `hitung_diskon(total)` $\rightarrow$ *return type* (berparameter)
    * `tampilkan_barang()` $\rightarrow$ *non-return type*
* **Class $\mathbf{Keranjang}$**:
    * *State*: $\mathbf{self.isi}$ (list indeks barang), $\mathbf{self.total\_belanja}$ (akumulator)
    * *Method non-return*: $\mathbf{tambah\_barang}$, $\mathbf{hapus\_barang}$, $\mathbf{checkout}$, $\mathbf{tampilkan\_isi}$
    * *Method return*: $\mathbf{jumlah\_barang}$
* **Loop interaktif**: $\mathbf{while True}$ untuk menu tambah, hapus, *checkout*.

---

## ▶️ Cara Menjalankan

1.  Pastikan **Python 3** telah terpasang.
2.  Simpan program sebagai `keranjang_toko_retro.py`.
3.  Jalankan melalui terminal:

    ```bash
    python keranjang_toko_retro.py
    ```

### 🏷️ Watermark

*Watermark* **Kelompok 16** disertakan pada *banner* ASCII di *header* program.

---

## 👥 Anggota Kelompok

| NIM | Nama |
| :--- | :--- |
| 21120125130064 | NOVEN MILETANO ARGANI HERLAMBANG |
| 21120125130065 | LENITA AYUNINGTIAS |
| 21120125130066 | ABEL HIDAYAT |
| 21120125130067 | MUHAMMAD YUSUF SINTARA |

## 📄 Lisensi

Proyek ini dibuat untuk keperluan tugas akademik dan pembelajaran. Penggunaan di luar konteks akademik mengikuti kebijakan institusi dan dosen pengampu.