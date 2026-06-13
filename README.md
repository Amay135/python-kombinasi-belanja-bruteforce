# Python Kombinasi Belanja Brute Force

Program Python sederhana untuk mencari seluruh kemungkinan kombinasi pembelian tiga jenis barang (A, B, dan C) berdasarkan harga masing-masing barang dengan batas total uang yang tersedia menggunakan metode Brute Force dan Nested Loop.

## Deskripsi

Program ini menghitung semua kemungkinan jumlah barang A, B, dan C yang dapat dibeli dengan anggaran maksimal Rp10.000. Setiap kombinasi diperiksa apakah total harganya tidak melebihi batas anggaran. Jika memenuhi syarat, kombinasi tersebut akan ditampilkan ke layar.

Program ini merupakan contoh penerapan algoritma **Brute Force**, yaitu mencoba seluruh kemungkinan solusi yang tersedia untuk menemukan kombinasi yang valid.

## Data yang Digunakan

| Variabel | Nilai |
|-----------|---------|
| Uang Total | Rp10.000 |
| Harga Barang A | Rp2.000 |
| Harga Barang B | Rp3.000 |
| Harga Barang C | Rp5.000 |

## Kode Program

```python
uang_total = 10000
harga_A = 2000
harga_B = 3000
harga_C = 5000

for A in range(uang_total // harga_A + 1):
    for B in range(uang_total // harga_B + 1):
        for C in range(uang_total // harga_C + 1):
            total = (A * harga_A) + (B * harga_B) + (C * harga_C)

            if total <= uang_total:
                print(f"A={A}, B={B}, C={C} -> Total: {total}")
```

## Cara Kerja Program

1. Menentukan jumlah uang yang tersedia sebesar Rp10.000.
2. Menentukan harga masing-masing barang.
3. Menggunakan tiga nested loop untuk mencoba seluruh kemungkinan jumlah barang A, B, dan C.
4. Menghitung total harga dari setiap kombinasi.
5. Memeriksa apakah total harga tidak melebihi anggaran.
6. Menampilkan kombinasi yang memenuhi syarat.

## Contoh Output

```text
A=0, B=0, C=0 -> Total: 0
A=0, B=0, C=1 -> Total: 5000
A=0, B=0, C=2 -> Total: 10000
A=0, B=1, C=0 -> Total: 3000
A=0, B=1, C=1 -> Total: 8000
...
```

## Konsep Pemrograman yang Digunakan

- Variabel
- Operator Aritmatika
- Perulangan (Loop)
- Nested Loop
- Percabangan (If Statement)
- Brute Force Algorithm
- String Formatting (f-string)

## Struktur Repository

```text
python-kombinasi-belanja-bruteforce/
│
├── kombinasi_belanja.py
├── README.md
└── .gitignore
```

## Cara Menjalankan Program

1. Pastikan Python 3 telah terinstal.
2. Simpan kode program dalam file `kombinasi_belanja.py`.
3. Buka terminal atau command prompt.
4. Jalankan perintah berikut:

```bash
python kombinasi_belanja.py
```

5. Program akan menampilkan seluruh kombinasi pembelian yang memenuhi batas anggaran.

## Tujuan Program

Program ini dibuat sebagai latihan untuk memahami penggunaan nested loop dan algoritma brute force dalam menyelesaikan masalah pencarian kombinasi pada pemrograman Python.

## Author

**Amay**  
Mata Kuliah: Pemrograman Dasar
