# README

## Penjelasan File `Tugas.py`

File `Tugas.py` berisi program **sistem pakar diagnosa kerusakan komputer/laptop** berbasis GUI menggunakan `tkinter`. Program ini membantu pengguna mengenali kemungkinan jenis kerusakan perangkat berdasarkan gejala yang dipilih saat menjawab pertanyaan.

## Tujuan Program

Tujuan dari program ini adalah:

- menerima input gejala dari pengguna,
- mencocokkan gejala tersebut dengan basis pengetahuan,
- menampilkan kemungkinan kerusakan perangkat yang sesuai.

## Sistem Pakar yang Digunakan

Sistem pakar pada file ini menggunakan pendekatan **rule-based expert system** atau **sistem pakar berbasis aturan**.

Penjelasannya:

- Pengetahuan sistem disimpan dalam variabel `database_kerusakan`
- Setiap jenis kerusakan memiliki daftar gejala tertentu
- Jika gejala yang dipilih pengguna memenuhi seluruh syarat suatu kerusakan, maka kerusakan tersebut dianggap terdeteksi

Contoh aturan:

- `Masalah RAM` memiliki gejala:
  - `layar_biru_bsod`
  - `sering_hang`
  - `bunyi_beep_berulang`

Artinya, jika semua gejala itu dipilih pengguna, maka sistem akan menyimpulkan kemungkinan kerusakan adalah **Masalah RAM**.

Metode penalaran yang digunakan adalah **forward chaining sederhana**, karena program:

1. memulai dari fakta/gejala yang diberikan pengguna,
2. menyimpan gejala tersebut,
3. lalu mencocokkan fakta itu ke aturan yang ada,
4. kemudian menghasilkan kesimpulan berupa jenis kerusakan.

## Struktur Program

Pada `Tugas.py` ada beberapa bagian utama:

### 1. Import Library

Program mengimpor:

- `tkinter` untuk membuat tampilan GUI
- `messagebox` untuk menampilkan hasil diagnosa

### 2. Basis Pengetahuan

Basis pengetahuan disimpan pada:

```python
database_kerusakan = {
    ...
}
```

Bagian ini berisi daftar jenis kerusakan dan gejala-gejala yang menjadi syaratnya.

Contoh kerusakan yang tersedia:

- Masalah RAM
- Masalah Harddisk/SSD
- Overheat
- Masalah Power Supply/Baterai
- Masalah VGA/Layar

### 3. Daftar Pertanyaan Gejala

Program menyimpan daftar pertanyaan di variabel:

```python
semua_gejala = [
    ...
]
```

Setiap item terdiri dari:

- kode gejala
- kalimat pertanyaan yang akan ditampilkan ke pengguna

Contoh:

- `("booting_lama", "Apakah proses masuk ke Windows/OS sangat lama?")`

### 4. Kelas `AplikasiPakarKomputer`

Program utama dijalankan melalui class:

```python
class AplikasiPakarKomputer:
```

Class ini bertugas mengatur tampilan, menerima jawaban pengguna, dan melakukan diagnosa.

## Alur Program

Berikut alur kerja program pada `Tugas.py`:

### 1. Program dijalankan

Saat file dijalankan, Python akan mengeksekusi bagian:

```python
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakarKomputer(root)
    root.mainloop()
```

Bagian ini membuat jendela aplikasi dan menjalankan GUI.

### 2. Tampilan awal muncul

Pada method `__init__()`, program:

- membuat judul jendela,
- menentukan ukuran jendela,
- menyiapkan label,
- menyiapkan tombol `Mulai Diagnosa`,
- menyiapkan tombol jawaban `YA` dan `TIDAK`.

Di tahap ini juga dibuat:

- `self.gejala_terpilih = []` untuk menyimpan gejala yang dijawab "YA"
- `self.index_pertanyaan = 0` untuk menandai urutan pertanyaan

### 3. Pengguna menekan tombol mulai

Ketika tombol `Mulai Diagnosa` ditekan, method `mulai_tanya()` akan dijalankan.

Method ini:

- menyembunyikan tombol mulai,
- menampilkan tombol jawaban,
- memanggil `tampilkan_pertanyaan()`.

### 4. Pertanyaan gejala ditampilkan satu per satu

Method `tampilkan_pertanyaan()` akan:

- mengambil data gejala berdasarkan `self.index_pertanyaan`,
- menampilkan pertanyaan ke label.

Jika semua pertanyaan sudah habis, program akan lanjut ke `proses_diagnosa()`.

### 5. Pengguna menjawab YA atau TIDAK

Saat tombol jawaban ditekan, method `jawab(pilihan)` dipanggil.

Prosesnya:

- jika jawaban adalah `y`, kode gejala disimpan ke `self.gejala_terpilih`
- index pertanyaan ditambah 1
- program menampilkan pertanyaan berikutnya

Bagian ini berperan sebagai **working memory**, yaitu tempat penyimpanan fakta sementara yang diperoleh dari pengguna.

### 6. Sistem melakukan diagnosa

Setelah semua pertanyaan selesai, method `proses_diagnosa()` dijalankan.

Langkah pada method ini:

1. `self.gejala_terpilih` diubah menjadi `set`
2. program memeriksa setiap aturan di `database_kerusakan`
3. setiap daftar gejala syarat dibandingkan dengan gejala yang dipilih pengguna
4. pencocokan dilakukan dengan `issubset()`

Logikanya:

- jika seluruh gejala syarat suatu kerusakan ada di gejala pengguna, maka kerusakan itu dimasukkan ke hasil

### 7. Hasil ditampilkan

Jika ditemukan kecocokan, program menampilkan kemungkinan kerusakan melalui `messagebox.showinfo()`.

Jika tidak ada aturan yang cocok, program menampilkan pesan bahwa sistem tidak menemukan kerusakan yang spesifik dan menyarankan membawa perangkat ke teknisi.

Setelah itu aplikasi ditutup dengan:

```python
self.root.destroy()
```

## Komponen Sistem Pakar pada `Tugas.py`

Dalam konteks sistem pakar, file ini memiliki komponen berikut:

- **Knowledge Base**
  - disimpan pada `database_kerusakan`
  - berisi pengetahuan pakar tentang hubungan gejala dan kerusakan
- **Working Memory**
  - disimpan pada `self.gejala_terpilih`
  - berisi fakta/gejala yang dipilih pengguna selama konsultasi
- **Inference Engine**
  - dijalankan pada method `proses_diagnosa()`
  - bertugas mencocokkan fakta dengan aturan menggunakan `issubset()`
- **User Interface**
  - dibuat dengan `tkinter`
  - memungkinkan pengguna berinteraksi lewat tombol dan pertanyaan

## Kesimpulan

`Tugas.py` merupakan implementasi sistem pakar sederhana untuk diagnosa kerusakan komputer/laptop. Sistem ini memakai pendekatan berbasis aturan dengan alur:

1. pengguna menjawab gejala,
2. sistem menyimpan jawaban,
3. sistem mencocokkan jawaban dengan basis pengetahuan,
4. sistem menampilkan hasil diagnosa.

Dengan struktur tersebut, `Tugas.py` sudah menunjukkan komponen dasar sistem pakar, yaitu basis pengetahuan, working memory, mesin inferensi, dan antarmuka pengguna.
