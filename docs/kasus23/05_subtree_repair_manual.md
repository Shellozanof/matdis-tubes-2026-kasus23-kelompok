# 05. Perhitungan Subtree Repair Manual

Dokumen ini berisi perhitungan manual algoritma **Subtree Repair** pada
skenario tumpahan soda api, sebagai pembuktian bahwa keluaran program
`SubtreeRepairMST` benar.

## Kondisi awal

MST awal adalah hasil Kruskal pada kondisi normal: 20 edge dengan total
bobot **122.31** (lihat [04_kruskal_manual.md](04_kruskal_manual.md)).
Skenario berisi 6 event `DYNAMIC_EDGE_WEIGHT` pada ruas jalan yang
terkena tumpahan. Event diproses berurutan, sehingga MST hasil satu event
menjadi titik awal event berikutnya.

## Prinsip

Saat bobot satu edge berubah, MST tidak dihitung ulang dari nol. Pada
kasus ini seluruh event adalah kenaikan bobot pada tree edge, sehingga
langkahnya sama:

1. Edge dipotong dari pohon, sehingga pohon terbagi menjadi dua subtree,
yaitu S dan V - S.
2. Semua edge graf yang menyeberang S dan V - S didaftar, termasuk edge
yang dipotong dengan bobot barunya.
3. Edge termurah dipasang sebagai pengganti (cut property). Jika edge
termurah adalah edge lama itu sendiri, struktur MST tidak berubah dan
hanya bobotnya yang diperbarui.

## Event 1: edge N-1 - N-10 (0 - 9), bobot 1.57 -> 15.70

**Jenis edge:** tree edge (edge ke-5 pada MST awal), bobot naik.
Maka MST dipotong pada edge tersebut lalu dicari edge pengganti.

**Pemotongan pohon.** Edge 0 - 9 dipotong sehingga pohon terbagi dua:

- S = {0, 11, 13, 14, 16, 17, 18}
(N-1, N-12, N-14, N-15, N-17, N-18, N-19)
- V - S = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 19, 20}
(14 node lainnya)

**Edge penyeberang S dan V - S (diurutkan naik):**

| Edge (id) | Edge (nama) | Bobot |
| --- | --- | --- |
| 0 - 12 | N-1 - N-13 | 2.55 |
| 12 - 16 | N-13 - N-17 | 14.59 |
| 0 - 9 | N-1 - N-10 | 15.70 (edge yang dipotong, bobot baru) |
| 7 - 18 | N-8 - N-19 | 18.43 |
| 12 - 13 | N-13 - N-14 | 18.90 |
| 4 - 18 | N-5 - N-19 | 19.59 |
| 18 - 19 | N-19 - N-20 | 19.94 |
| 18 - 20 | N-19 - N-21 | 21.51 |
| 13 - 15 | N-14 - N-16 | 26.66 |
| 1 - 18 | N-2 - N-19 | 34.02 |

**Edge pengganti:** 0 - 12 (N-1 - N-13) dengan bobot 2.55, yang paling
kecil di antara semua edge penyeberang.

**Hasil:** edge 0 - 9 dibuang dan edge 0 - 12 dipasang.
Total = 122.31 - 1.57 + 2.55 = **123.29**.

## Event 2: edge N-10 - N-13 (9 - 12), bobot 1.34 -> 13.40

**Jenis edge:** tree edge (edge ke-2 pada MST awal), bobot naik.

**Pemotongan pohon.** Setelah Event 1, node 9 (N-10) hanya tersambung
ke pohon lewat edge 9 - 12. Jika edge ini dipotong:

- S = {9}
- V - S = 20 node lainnya (semua node kecuali 9)

**Edge penyeberang S dan V - S:**

| Edge (id) | Edge (nama) | Bobot |
| --- | --- | --- |
| 9 - 12 | N-10 - N-13 | 13.40 (edge yang dipotong, bobot baru) |
| 0 - 9 | N-1 - N-10 | 15.70 |

**Edge pengganti:** tidak ada yang lebih murah. Edge lama 9 - 12 dengan
bobot barunya (13.40) tetap yang termurah, sehingga struktur MST tidak
berubah dan hanya bobotnya yang diperbarui.

**Hasil:** tidak ada edge yang dibuang atau dipasang.
Total = 123.29 - 1.34 + 13.40 = **135.35**.

## Event 3: edge N-1 - N-13 (0 - 12), bobot 2.55 -> 25.50

**Jenis edge:** tree edge (dipasang pada Event 1), bobot naik.

**Pemotongan pohon.** Edge 0 - 12 dipotong:

- S = {0, 11, 13, 14, 16, 17, 18}
(N-1, N-12, N-14, N-15, N-17, N-18, N-19)
- V - S = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 15, 19, 20}

**Edge penyeberang S dan V - S (diurutkan naik):**

| Edge (id) | Edge (nama) | Bobot |
| --- | --- | --- |
| 12 - 16 | N-13 - N-17 | 14.59 |
| 0 - 9 | N-1 - N-10 | 15.70 |
| 7 - 18 | N-8 - N-19 | 18.43 |
| 12 - 13 | N-13 - N-14 | 18.90 |
| 4 - 18 | N-5 - N-19 | 19.59 |
| 18 - 19 | N-19 - N-20 | 19.94 |
| 18 - 20 | N-19 - N-21 | 21.51 |
| 0 - 12 | N-1 - N-13 | 25.50 (edge yang dipotong, bobot baru) |
| 13 - 15 | N-14 - N-16 | 26.66 |
| 1 - 18 | N-2 - N-19 | 34.02 |

**Edge pengganti:** 12 - 16 (N-13 - N-17) dengan bobot 14.59.

**Hasil:** edge 0 - 12 dibuang dan edge 12 - 16 dipasang.
Total = 135.35 - 2.55 + 14.59 = **147.39**.

## Event 4: edge N-9 - N-13 (8 - 12), bobot 5.38 -> 53.80

**Jenis edge:** tree edge (edge ke-13 pada MST awal), bobot naik.

**Pemotongan pohon.** Edge 8 - 12 dipotong:

- S = {1, 2, 3, 4, 6, 7, 8, 10, 15, 19, 20}
(N-2, N-3, N-4, N-5, N-7, N-8, N-9, N-11, N-16, N-20, N-21)
- V - S = {0, 5, 9, 11, 12, 13, 14, 16, 17, 18}
(N-1, N-6, N-10, N-12, N-13, N-14, N-15, N-17, N-18, N-19)

**Edge penyeberang S dan V - S (diurutkan naik):**

| Edge (id) | Edge (nama) | Bobot |
| --- | --- | --- |
| 1 - 12 | N-2 - N-13 | 5.55 |
| 7 - 18 | N-8 - N-19 | 18.43 |
| 4 - 18 | N-5 - N-19 | 19.59 |
| 18 - 19 | N-19 - N-20 | 19.94 |
| 18 - 20 | N-19 - N-21 | 21.51 |
| 13 - 15 | N-14 - N-16 | 26.66 |
| 1 - 18 | N-2 - N-19 | 34.02 |
| 8 - 12 | N-9 - N-13 | 53.80 (edge yang dipotong, bobot baru) |

**Edge pengganti:** 1 - 12 (N-2 - N-13) dengan bobot 5.55.

**Hasil:** edge 8 - 12 dibuang dan edge 1 - 12 dipasang.
Total = 147.39 - 5.38 + 5.55 = **147.56**.

## Event 5: edge N-2 - N-13 (1 - 12), bobot 5.55 -> 55.50

**Jenis edge:** tree edge (dipasang pada Event 4), bobot naik.

**Pemotongan pohon.** Edge 1 - 12 dipotong. Pembagian node sama dengan
Event 4:

- S = {1, 2, 3, 4, 6, 7, 8, 10, 15, 19, 20}
- V - S = {0, 5, 9, 11, 12, 13, 14, 16, 17, 18}

**Edge penyeberang S dan V - S (diurutkan naik):**

| Edge (id) | Edge (nama) | Bobot |
| --- | --- | --- |
| 7 - 18 | N-8 - N-19 | 18.43 |
| 4 - 18 | N-5 - N-19 | 19.59 |
| 18 - 19 | N-19 - N-20 | 19.94 |
| 18 - 20 | N-19 - N-21 | 21.51 |
| 13 - 15 | N-14 - N-16 | 26.66 |
| 1 - 18 | N-2 - N-19 | 34.02 |
| 8 - 12 | N-9 - N-13 | 53.80 |
| 1 - 12 | N-2 - N-13 | 55.50 (edge yang dipotong, bobot baru) |

**Edge pengganti:** 7 - 18 (N-8 - N-19) dengan bobot 18.43.

**Hasil:** edge 1 - 12 dibuang dan edge 7 - 18 dipasang.
Total = 147.56 - 5.55 + 18.43 = **160.44**.

## Event 6: edge N-2 - N-9 (1 - 8), bobot 0.83 -> 8.30

**Jenis edge:** tree edge (edge ke-1 pada MST awal), bobot naik.

**Pemotongan pohon.** Setelah Event 4, node 8 (N-9) tinggal tersambung
lewat edge 1 - 8 saja. Jika edge ini dipotong:

- S = semua node kecuali 8 (20 node)
- V - S = {8}

**Edge penyeberang S dan V - S:**

| Edge (id) | Edge (nama) | Bobot |
| --- | --- | --- |
| 1 - 8 | N-2 - N-9 | 8.30 (edge yang dipotong, bobot baru) |
| 8 - 12 | N-9 - N-13 | 53.80 |

**Edge pengganti:** tidak ada yang lebih murah. Edge lama 1 - 8 dengan
bobot barunya tetap yang termurah, sehingga struktur MST tidak berubah.

**Hasil:** tidak ada edge yang dibuang atau dipasang.
Total = 160.44 - 0.83 + 8.30 = **167.91**.

## Ringkasan 6 event

| Event | Edge naik | Bobot | S (jumlah node) | Kandidat termurah | Keputusan | Total |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 - 9 | 1.57 -> 15.70 | 7 | 0 - 12 (2.55) | Diganti: 0 - 9 keluar, 0 - 12 masuk | 123.29 |
| 2 | 9 - 12 | 1.34 -> 13.40 | 1 | 9 - 12 (13.40) | Tetap | 135.35 |
| 3 | 0 - 12 | 2.55 -> 25.50 | 7 | 12 - 16 (14.59) | Diganti: 0 - 12 keluar, 12 - 16 masuk | 147.39 |
| 4 | 8 - 12 | 5.38 -> 53.80 | 11 | 1 - 12 (5.55) | Diganti: 8 - 12 keluar, 1 - 12 masuk | 147.56 |
| 5 | 1 - 12 | 5.55 -> 55.50 | 11 | 7 - 18 (18.43) | Diganti: 1 - 12 keluar, 7 - 18 masuk | 160.44 |
| 6 | 1 - 8 | 0.83 -> 8.30 | 20 | 1 - 8 (8.30) | Tetap | 167.91 |


## MST akhir setelah 6 event

| No | Edge (id) | Bobot |
| --- | --- | --- |
| 1 | 15 - 20 | 1.45 |
| 2 | 3 - 6 | 1.49 |
| 3 | 5 - 12 | 1.69 |
| 4 | 4 - 19 | 1.91 |
| 5 | 4 - 7 | 2.08 |
| 6 | 0 - 11 | 2.39 |
| 7 | 4 - 20 | 3.47 |
| 8 | 10 - 19 | 3.86 |
| 9 | 1 - 15 | 5.20 |
| 10 | 13 - 14 | 5.46 |
| 11 | 1 - 8 | 8.30 |
| 12 | 6 - 19 | 8.70 |
| 13 | 17 - 18 | 10.83 |
| 14 | 16 - 17 | 12.06 |
| 15 | 9 - 12 | 13.40 |
| 16 | 0 - 17 | 13.86 |
| 17 | 12 - 16 | 14.59 |
| 18 | 11 - 13 | 16.98 |
| 19 | 7 - 18 | 18.43 |
| 20 | 2 - 3 | 21.76 |
| | **Total** | **167.91** |

## Kesimpulan

Dari 6 event, 4 event (1, 3, 4, 5) menghasilkan pergantian edge dan 2
event (2, 6) tidak mengubah struktur MST karena edge lama tetap yang
termurah di potongannya. Total bobot naik dari 122.31 menjadi 167.91,
karena ruas arteri di sekitar tumpahan digantikan jalur yang lebih
panjang atau lebih sempit. Jalur koordinasi dari N-1 (Kec. Cikalong Wetan) ke N-21 (GT Cikamuning)
yang semula melewati ruas arteri (N-1, N-10, N-13, N-9, N-2, N-16, N-21)
kini dialihkan lewat jalur barat: N-1, N-18, N-19, N-8, N-5, N-21.

Dua ruas tumpahan tetap berada di MST akhir (9 - 12 dan 1 - 8), karena
sambungan alternatif bagi N-10 (RSUD Cikalong Wetan) dan N-9 (Puskesmas
Sumur Bandung) juga merupakan ruas tumpahan dengan bobot yang lebih
tinggi, yaitu 0 - 9 (15.70) untuk N-10 dan 8 - 12 (53.80) untuk N-9.
Maka kedua fasilitas kesehatan itu tetap terhubung lewat ruas tumpahan
yang bobotnya paling kecil di antara pilihan yang ada.

Pada Subtree Repair, kandidat yang dibandingkan di tiap event hanya edge
penyeberang potongan, yaitu 10, 2, 10, 8, 8, dan 2 edge (total 40 pemeriksaan, dibandingkan 6 × 40 = 240 pemeriksaan jika Kruskal diulang di setiap event). Jika memakai Kruskal ulang dari nol, daftar sampai 40 edge
harus diurutkan dan diperiksa ulang di setiap event. Hasil akhirnya sama,
dan optimalitas dijamin oleh cut property.