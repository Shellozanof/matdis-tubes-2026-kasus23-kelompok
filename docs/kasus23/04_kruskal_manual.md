# 04. Perhitungan Kruskal Manual (Kondisi Awal)

Dokumen ini berisi perhitungan manual algoritma **Kruskal** untuk membangun Minimum Spanning Tree (MST) pada kondisi normal (sebelum event tumpahan soda api terjadi) sebagai pembuktian bahwa keluaran program `StaticKruskal` benar.

## Kondisi awal

- Jumlah node: **21 node** (`N-1` sampai `N-21`, atau id YAML `0` sampai `20`).
- Jumlah edge: **40 edge** tak berarah berbobot (data dari [03_model_graph.md](03_model_graph.md) dan `cases/scenarios/case_23_tumpahan_cairan_kimia.yaml`).
- Awalnya terdapat **21 komponen terpisah**, masing-masing berisi 1 node: `{N-1}, {N-2}, ..., {N-21}`.
- Seluruh 40 edge diurutkan menaik berdasarkan bobotnya (dari terkecil ke terbesar).
- Algoritma memproses edge satu per satu:
  - **Ambil** jika kedua ujung node masih berada di komponen yang berbeda, lalu gabungkan kedua komponen tersebut.
  - **Tolak** jika kedua ujung node sudah berada di komponen yang sama (akan membentuk *cycle*).
- Algoritma berhenti setelah **20 edge** terpilih (`n - 1 = 21 - 1 = 20`).

## Tabel langkah Kruskal

| Urutan | Edge (id) | Edge (nama) | Bobot | Keputusan | Alasan | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 - 8 | N-2 - N-9 | 0.83 | Ambil (1/20) | Beda komponen; gabung `{N-2}` dan `{N-9}` | 0.83 |
| 2 | 9 - 12 | N-10 - N-13 | 1.34 | Ambil (2/20) | Beda komponen; gabung `{N-10}` dan `{N-13}` | 2.17 |
| 3 | 15 - 20 | N-16 - N-21 | 1.45 | Ambil (3/20) | Beda komponen; gabung `{N-16}` dan `{N-21}` | 3.62 |
| 4 | 3 - 6 | N-4 - N-7 | 1.49 | Ambil (4/20) | Beda komponen; gabung `{N-4}` dan `{N-7}` | 5.11 |
| 5 | 0 - 9 | N-1 - N-10 | 1.57 | Ambil (5/20) | Beda komponen; gabung `{N-1}` dengan `{N-10, N-13}` | 6.68 |
| 6 | 5 - 12 | N-6 - N-13 | 1.69 | Ambil (6/20) | Beda komponen; gabung `{N-6}` dengan `{N-1, N-10, N-13}` | 8.37 |
| 7 | 4 - 19 | N-5 - N-20 | 1.91 | Ambil (7/20) | Beda komponen; gabung `{N-5}` dan `{N-20}` | 10.28 |
| 8 | 4 - 7 | N-5 - N-8 | 2.08 | Ambil (8/20) | Beda komponen; gabung `{N-5, N-20}` dengan `{N-8}` | 12.36 |
| 9 | 0 - 11 | N-1 - N-12 | 2.39 | Ambil (9/20) | Beda komponen; gabung `{N-1, N-6, N-10, N-13}` dengan `{N-12}` | 14.75 |
| 10 | 0 - 12 | N-1 - N-13 | 2.55 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-1 -> N-10 -> N-13` | 14.75 |
| 11 | 7 - 19 | N-8 - N-20 | 2.90 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-8 -> N-5 -> N-20` | 14.75 |
| 12 | 4 - 20 | N-5 - N-21 | 3.47 | Ambil (10/20) | Beda komponen; gabung `{N-5, N-8, N-20}` dengan `{N-16, N-21}` | 18.22 |
| 13 | 19 - 20 | N-20 - N-21 | 3.81 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-20 -> N-5 -> N-21` | 18.22 |
| 14 | 10 - 19 | N-11 - N-20 | 3.86 | Ambil (11/20) | Beda komponen; gabung `{N-11}` dengan komponen Padalarang–Cikamuning (5 node) | 22.08 |
| 15 | 7 - 20 | N-8 - N-21 | 4.00 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-8 -> N-5 -> N-21` | 22.08 |
| 16 | 1 - 15 | N-2 - N-16 | 5.20 | Ambil (12/20) | Beda komponen; gabung `{N-2, N-9}` dengan komponen Padalarang–Cikamuning (6 node) | 27.28 |
| 17 | 8 - 12 | N-9 - N-13 | 5.38 | Ambil (13/20) | Beda komponen; gabung komponen selatan (8 node) dengan komponen utara Cikalong (5 node) | 32.66 |
| 18 | 13 - 14 | N-14 - N-15 | 5.46 | Ambil (14/20) | Beda komponen; gabung `{N-14}` dan `{N-15}` | 38.12 |
| 19 | 1 - 12 | N-2 - N-13 | 5.55 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-2 -> N-9 -> N-13` | 38.12 |
| 20 | 6 - 19 | N-7 - N-20 | 8.70 | Ambil (15/20) | Beda komponen; gabung `{N-4, N-7}` dengan komponen utama (13 node) | 46.82 |
| 21 | 3 - 19 | N-4 - N-20 | 9.29 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-4 -> N-7 -> N-20` | 46.82 |
| 22 | 6 - 7 | N-7 - N-8 | 9.57 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-7 -> N-20 -> N-5 -> N-8` | 46.82 |
| 23 | 3 - 7 | N-4 - N-8 | 10.14 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-4 -> N-7 -> N-20 -> N-5 -> N-8` | 46.82 |
| 24 | 17 - 18 | N-18 - N-19 | 10.83 | Ambil (16/20) | Beda komponen; gabung `{N-18}` dan `{N-19}` | 57.65 |
| 25 | 16 - 17 | N-17 - N-18 | 12.06 | Ambil (17/20) | Beda komponen; gabung `{N-17}` dengan `{N-18, N-19}` | 69.71 |
| 26 | 0 - 17 | N-1 - N-18 | 13.86 | Ambil (18/20) | Beda komponen; gabung komponen utama (15 node) dengan jalur barat `{N-17, N-18, N-19}` | 83.57 |
| 27 | 12 - 16 | N-13 - N-17 | 14.59 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-13 -> N-10 -> N-1 -> N-18 -> N-17` | 83.57 |
| 28 | 0 - 16 | N-1 - N-17 | 15.73 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-1 -> N-18 -> N-17` | 83.57 |
| 29 | 11 - 13 | N-12 - N-14 | 16.98 | Ambil (19/20) | Beda komponen; gabung komponen utama (18 node) dengan jalur timur `{N-14, N-15}` | 100.55 |
| 30 | 11 - 14 | N-12 - N-15 | 17.05 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-12 -> N-14 -> N-15` | 100.55 |
| 31 | 7 - 18 | N-8 - N-19 | 18.43 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-8 -> N-5 -> N-21 -> N-16 -> N-2 -> N-9 -> N-13 -> N-10 -> N-1 -> N-18 -> N-19` | 100.55 |
| 32 | 12 - 13 | N-13 - N-14 | 18.90 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-13 -> N-10 -> N-1 -> N-12 -> N-14` | 100.55 |
| 33 | 4 - 18 | N-5 - N-19 | 19.59 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-5 -> N-21 -> N-16 -> N-2 -> N-9 -> N-13 -> N-10 -> N-1 -> N-18 -> N-19` | 100.55 |
| 34 | 18 - 19 | N-19 - N-20 | 19.94 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-19 -> N-18 -> N-1 -> N-10 -> N-13 -> N-9 -> N-2 -> N-16 -> N-21 -> N-5 -> N-20` | 100.55 |
| 35 | 18 - 20 | N-19 - N-21 | 21.51 | Tolak | Satu komponen (*cycle*): sudah tersambung lewat `N-19 -> N-18 -> N-1 -> N-10 -> N-13 -> N-9 -> N-2 -> N-16 -> N-21` | 100.55 |
| 36 | 2 - 3 | N-3 - N-4 | 21.76 | Ambil (20/20) | Beda komponen; gabung `{N-3}` dengan 20 node lainnya sehingga seluruh 21 node terhubung | 122.31 |

Setelah langkah ke-36, sudah terkumpul **20 edge** (`21 - 1`), sehingga proses Kruskal berhenti. Empat edge tersisa tidak perlu diperiksa lagi:

- Urutan 37: `2 - 6` (`N-3 - N-7`), bobot `22.68`
- Urutan 38: `13 - 15` (`N-14 - N-16`), bobot `26.66`
- Urutan 39: `2 - 19` (`N-3 - N-20`), bobot `30.45`
- Urutan 40: `1 - 18` (`N-2 - N-19`), bobot `34.02`

## Daftar 20 edge MST awal

| No | Edge (id) | Edge (nama) | Keterangan Node | Bobot |
| --- | --- | --- | --- | --- |
| 1 | 1 - 8 | N-2 - N-9 | Cikamuning – Puskesmas Sumur Bandung | 0.83 |
| 2 | 9 - 12 | N-10 - N-13 | RSUD Cikalong Wetan – ALT2 Simpang Tengah | 1.34 |
| 3 | 15 - 20 | N-16 - N-21 | ALT5 Simpang Selatan – GT Cikamuning | 1.45 |
| 4 | 3 - 6 | N-4 - N-7 | Polres Cimahi – RSUD Cibabat | 1.49 |
| 5 | 0 - 9 | N-1 - N-10 | Kec. Cikalong Wetan – RSUD Cikalong Wetan | 1.57 |
| 6 | 5 - 12 | N-6 - N-13 | Polsek Cikalong Wetan – ALT2 Simpang Tengah | 1.69 |
| 7 | 4 - 19 | N-5 - N-20 | Polsek Padalarang – ALT9 Simpang Padalarang | 1.91 |
| 8 | 4 - 7 | N-5 - N-8 | Polsek Padalarang – Puskesmas Padalarang | 2.08 |
| 9 | 0 - 11 | N-1 - N-12 | Kec. Cikalong Wetan – ALT1 Simpang Utara | 2.39 |
| 10 | 4 - 20 | N-5 - N-21 | Polsek Padalarang – GT Cikamuning | 3.47 |
| 11 | 10 - 19 | N-11 - N-20 | DLH KBB – ALT9 Simpang Padalarang | 3.86 |
| 12 | 1 - 15 | N-2 - N-16 | Cikamuning – ALT5 Simpang Selatan | 5.20 |
| 13 | 8 - 12 | N-9 - N-13 | Puskesmas Sumur Bandung – ALT2 Simpang Tengah | 5.38 |
| 14 | 13 - 14 | N-14 - N-15 | ALT3 Simpang Timur – ALT4 Simpang Timur Laut | 5.46 |
| 15 | 6 - 19 | N-7 - N-20 | RSUD Cibabat – ALT9 Simpang Padalarang | 8.70 |
| 16 | 17 - 18 | N-18 - N-19 | ALT7 Simpang Cipeundeuy – ALT8 Simpang Rajamandala | 10.83 |
| 17 | 16 - 17 | N-17 - N-18 | ALT6 Simpang Barat – ALT7 Simpang Cipeundeuy | 12.06 |
| 18 | 0 - 17 | N-1 - N-18 | Kec. Cikalong Wetan – ALT7 Simpang Cipeundeuy | 13.86 |
| 19 | 11 - 13 | N-12 - N-14 | ALT1 Simpang Utara – ALT3 Simpang Timur | 16.98 |
| 20 | 2 - 3 | N-3 - N-4 | Polda Jabar – Polres Cimahi | 21.76 |
| | | | **Total bobot MST awal** | **122.31** |

Penjumlahan manual:

`0.83 + 1.34 + 1.45 + 1.49 + 1.57 + 1.69 + 1.91 + 2.08 + 2.39 + 3.47 + 3.86 + 5.20 + 5.38 + 5.46 + 8.70 + 10.83 + 12.06 + 13.86 + 16.98 + 21.76 = 122.31`

Dalam MST awal ini, jalur koordinasi utama dari `N-1` (Kec. Cikalong Wetan) ke `N-21` (GT Cikamuning) melewati ruas arteri utama: `N-1 -> N-10 -> N-13 -> N-9 -> N-2 -> N-16 -> N-21`.

## Pengecekan dengan program

Untuk mencocokkan perhitungan manual dengan program, jalankan:

```bash
python -m scripts.run_simulation cases/scenarios/case_23_tumpahan_cairan_kimia.yaml -a static_kruskal
```

Hasil perhitungan Kruskal manual di atas (20 edge MST terpilih, urutan 20 edge yang diambil dan 16 edge yang ditolak, serta total bobot **122.31**) sama persis dengan keluaran program `StaticKruskal`.
