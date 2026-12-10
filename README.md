# 🏛️ Sistem Pendataan dan Penyaluran Bantuan Sosial (Bansos)

Prototipe sistem berbasis terminal (console) menggunakan **Python** untuk mensimulasikan proses pendataan calon penerima, pemeriksaan kelayakan, pengelolaan stok, distribusi, dan pelaporan bantuan sosial.

> **Proyek Dasar Pemrograman** — Program Studi D-3 Teknik Informatika, Fakultas Vokasi, Universitas Sumatera Utara (Kelompok 8, KOM B1'26).

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-lightgrey)
![Status](https://img.shields.io/badge/Status-Prototipe%20Simulasi-orange)

---

## 📌 Latar Belakang

Keberhasilan program bantuan sosial sangat bergantung pada kualitas data penerima. Data yang tidak akurat atau tidak mutakhir dapat menyebabkan salah sasaran: yang berhak tidak menerima, sementara yang kurang memenuhi kriteria justru menerima. Pendataan manual juga rentan terhadap data tidak lengkap, sulit dicari, dan lambat diolah.

Proyek ini membangun prototipe sederhana untuk menggambarkan bagaimana digitalisasi dapat membantu pencatatan penerima, pemeriksaan kelayakan, pengelolaan stok, pencatatan distribusi, dan penyusunan laporan — sekaligus menerapkan konsep dasar pemrograman Python.

---

## ✨ Fitur

Program menyediakan 8 menu utama:

| No | Menu | Fungsi |
|----|------|--------|
| 1 | Tambah Data Penerima | Input 8 atribut calon penerima; ID dibuat otomatis |
| 2 | Tampilkan Data Penerima | Menampilkan seluruh data penerima yang tersimpan |
| 3 | Cek Kelayakan Penerima | Menghitung penghasilan per kapita, poin, dan status kelayakan |
| 4 | Kelola Jenis Bantuan | Menambah jenis bantuan beserta stok dan satuannya |
| 5 | Tampilkan Bantuan | Menampilkan daftar bantuan dan sisa stok |
| 6 | Distribusi Bantuan | Menyalurkan satu atau lebih jenis bantuan ke penerima yang layak |
| 7 | Laporan Distribusi | Rekapitulasi bantuan per penerima, total penerima, dan total transaksi |
| 8 | Keluar | Menghentikan program |

---

## 🧮 Sistem Penilaian Kelayakan

Kelayakan ditentukan dengan **sistem poin**. Penghasilan per kapita dihitung dari `penghasilan_keluarga / jumlah_anggota`.

| Kriteria | Kondisi | Poin |
|----------|---------|------|
| Penghasilan per kapita | ≤ Rp750.000 | +2 |
| Penghasilan per kapita | > Rp750.000 hingga Rp1.500.000 | +1 |
| Usia | ≥ 60 tahun | +1 |
| Disabilitas | Ya | +1 |
| Jumlah tanggungan | ≥ 3 orang | +1 |

**Total poin ≥ 2 → `Layak`**, selain itu → `Tidak Layak`.

> ⚠️ Kriteria dan bobot poin di atas dibuat oleh kelompok **hanya untuk keperluan simulasi pembelajaran** dan **bukan** standar resmi pemerintah dalam menetapkan penerima bantuan sosial.

---

## 🗂️ Struktur Data

Seluruh data disimpan di memori menggunakan tiga **list global** yang berisi **dictionary**:

```python
data_penerima = []
data_bantuan = []
data_distribusi = []
```

**`data_penerima`**

| Key | Tipe | Keterangan |
|-----|------|------------|
| `id` | int | ID unik, dibuat otomatis |
| `nama` | str | Nama calon penerima |
| `alamat` | str | Alamat domisili |
| `pekerjaan` | str | Mata pencaharian utama |
| `penghasilan_keluarga` | int | Total pendapatan keluarga per bulan (Rp) |
| `jumlah_anggota` | int | Jumlah anggota keluarga dalam satu KK |
| `jumlah_tanggungan` | int | Jumlah anggota yang menjadi tanggungan |
| `usia` | int | Usia (tahun) |
| `disabilitas` | str | `ya` / `tidak` |

**`data_bantuan`**

| Key | Tipe | Keterangan |
|-----|------|------------|
| `id` | int | ID unik jenis bantuan |
| `jenis` | str | Nama bantuan (mis. beras, minyak goreng, telur) |
| `stok` | int | Jumlah stok tersisa |
| `satuan` | str | Satuan (kg, liter, rak, dll.) |

**`data_distribusi`**

| Key | Tipe | Keterangan |
|-----|------|------------|
| `id_penerima` | int | Merujuk ke `id` pada `data_penerima` |
| `penerima` | str | Nama penerima |
| `bantuan` | str | Jenis bantuan yang disalurkan |
| `jumlah` | int | Kuantitas yang disalurkan |
| `satuan` | str | Satuan bantuan |

> Status kelayakan **tidak disimpan** di dalam dictionary, melainkan dihitung ulang setiap kali dibutuhkan lewat `hitung_kelayakan()` agar selalu sesuai data terkini.

---

## 🧩 Arsitektur Kode

Program dipecah menjadi 9 fungsi modular:

| Fungsi | Peran |
|--------|-------|
| `menu_utama()` | Menampilkan 8 pilihan menu |
| `hitung_kelayakan(penerima)` | Mengembalikan tuple `(status, poin, penghasilan_per_kapita)`; dipakai oleh modul cek kelayakan dan distribusi |
| `tambah_penerima()` | Input data penerima + validasi `jumlah_anggota >= 1` |
| `tampilkan_penerima()` | Menampilkan semua data penerima |
| `cek_kelayakan()` | Menampilkan rincian poin dan status tiap penerima |
| `kelola_bantuan()` | Menambah jenis bantuan, stok, dan satuan |
| `tampilkan_bantuan()` | Menampilkan daftar bantuan dan sisa stok |
| `distribusi_bantuan()` | Verifikasi kelayakan, pemilihan multi-bantuan, pengurangan stok, pencatatan transaksi |
| `laporan_distribusi()` | Rekap per penerima, total penerima, dan total transaksi |

**Konsep pemrograman yang diterapkan:**

- **Variabel & tipe data** — `int`, `str`, tuple
- **List & dictionary** — penyimpanan data dalam memori
- **Percabangan** — `if-elif-else` untuk skoring, *guard clause* validasi distribusi, dan navigasi menu
- **Perulangan** — `while True` (siklus menu, validasi input, transaksi multi-bantuan) dan `for`/`enumerate()` (iterasi data, pencarian linear, *nested loop* pada laporan)
- **Fungsi** — modularisasi dengan nilai kembalian ganda

### Validasi pada Distribusi

Sebelum bantuan disalurkan, program memeriksa:

- ketersediaan data penerima dan bantuan,
- ID penerima dan ID bantuan ditemukan,
- status penerima bukan `Tidak Layak`,
- stok masih tersedia (`stok > 0`),
- jumlah yang diinput lebih dari nol dan tidak melebihi stok.

---

## 🚀 Cara Menjalankan

**Prasyarat:** Python 3.x terpasang di komputer.

```bash
# 1. Clone repositori
git clone https://github.com/debzieezezez/Proyek_Daspro_bansos.git

# 2. Masuk ke direktori proyek
cd Proyek_Daspro_bansos

# 3. Jalankan program
python main.py
```

> Ganti `main.py` dengan nama file utama program di repositori ini jika berbeda.

### Contoh Tampilan Menu

```
==========================================
   SISTEM DISTRIBUSI DAN PENDATAAN BANSOS
==========================================
1. Tambah Data Penerima
2. Tampilkan Data Penerima
3. Cek Kelayakan Penerima
4. Kelola Jenis Bantuan
5. Tampilkan Bantuan
6. Distribusi Bantuan
7. Laporan Distribusi
8. Keluar
==========================================
Masukkan pilihan menu (1-8) :
```

### Alur Penggunaan yang Disarankan

1. **Menu 1** — daftarkan calon penerima.
2. **Menu 4** — tambahkan jenis bantuan beserta stok dan satuannya.
3. **Menu 3** — cek kelayakan penerima.
4. **Menu 6** — salurkan bantuan ke penerima yang layak (input `0` untuk mengakhiri pemilihan bantuan).
5. **Menu 7** — lihat laporan distribusi.

---

## ⚠️ Batasan

- Prototipe **simulasi** berbasis terminal; bukan sistem produksi.
- Data hanya tersimpan **di memori** — hilang saat program ditutup.
- Data masukan bersifat simulasi dan **tidak terhubung** dengan basis data kependudukan maupun sistem bansos pemerintah (termasuk DTSEN).
- Jenis bantuan dibatasi pada contoh bantuan tunai, pangan, dan pendidikan.
- Kriteria kelayakan bukan ketentuan resmi pemerintah.

---

## 🔭 Rencana Pengembangan

- Integrasi basis data permanen (**MySQL** atau **SQLite**) agar data penerima, stok, dan riwayat transaksi tersimpan aman.
- Antarmuka **GUI atau web** untuk memudahkan petugas lapangan.
- Penyempurnaan algoritma validasi dan integrasi data kependudukan resmi agar penentuan kelayakan lebih akurat dan objektif.

---

## 👥 Tim Pengembang — Kelompok 8 (KOM B1'26)

| Nama | NIM |
|------|-----|
| Berma Benjeva Tambun | 261712047 |
| Giovano Putra Mangaraja | 261712050 |
| Debora Juliana Pandiangan | 261712054 |
| Willy Harel Mulana | 261712061 |
| Fitzgerald Otnielovzky | 261712068 |
| Raisyah Aulia Lubis | 261712092 |

**Program Studi D-3 Teknik Informatika, Fakultas Vokasi, Universitas Sumatera Utara, Medan — 2026**

---

## 📚 Referensi

- Cafiero, C. (2025). *An Introduction to Programming and Computer Science with Python* (2nd ed.). University of Vermont.
- Kementerian Sosial RI. (2025). *Permensos Nomor 3 Tahun 2025 tentang Pemutakhiran dan Penggunaan DTSEN.*
- Kementerian Komunikasi dan Digital. (2026). *Digitalisasi bansos bikin penyaluran lebih tepat dan transparan.* InfoPublik.
- Prasetyo, T. D., Merini, D., & Wulandari, S. (2024). Digitalisasi penyelenggaraan bansos: Studi tentang strategi dan tantangan di Indonesia. *Indonesian Treasury Review, 9*(1), 71–86.
- Pakaya, R. (2025). Implementasi aplikasi SIDAK SOSIAL dalam meningkatkan efektivitas pendataan dan penyaluran bantuan sosial di Provinsi Gorontalo. *Journal of Software Engineering and Communication, 3*(2), 31–37.
- Kholisho, Y. N., et al. (2025). SITeMu: Sistem Informasi Temukung sebagai inovasi digitalisasi pendataan masyarakat desa. *Edumatic, 9*(3), 965–974.

---

## 📄 Lisensi

Proyek ini dibuat untuk keperluan pembelajaran akademik. Tambahkan lisensi (mis. MIT) di sini jika repositori akan dipublikasikan untuk umum.
