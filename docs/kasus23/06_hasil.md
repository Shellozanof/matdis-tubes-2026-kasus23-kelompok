# 06. Hasil Simulasi, Pembuktian, dan Benchmark

Dokumen ini berisi hasil program untuk Kasus 23, perbandingannya dengan perhitungan manual, dan hasil benchmark dua algoritma. Simulasi dijalankan dengan perintah:

```
python -m scripts.run_simulation cases/scenarios/case_23_tumpahan_cairan_kimia.yaml
```

Algoritma yang dipakai adalah `SubtreeRepairMST`: MST awal dibangun dengan Kruskal, lalu setiap event diperbaiki dengan Subtree Repair.

## 1. Output terminal

![Output simulasi bagian 1](img/terminal_simulasi_1.jpeg)

![Output simulasi bagian 2](img/terminal_simulasi_2.jpeg)

## 2. MST awal (kondisi normal)

Program menghasilkan MST dengan 20 edge dan **total bobot 122.31**. Jalur di dalam MST dari N-1 (Kec. Cikalong Wetan) ke N-21 (GT Cikamuning) adalah N-1, N-10, N-13, N-9, N-2, N-16, N-21. Jadi dalam kondisi normal, jalur koordinasi utama memang lewat jalan arteri Purwakarta-Padalarang.

![Snapshot kondisi awal](../../output/snapshot_case_23_tumpahan_cairan_kimia_01.png)

## 3. Perubahan MST di setiap event

| Event | Ruas yang ditutup | Bobot | Edge keluar MST | Edge masuk MST | Total MST |
| --- | --- | --- | --- | --- | --- |
| Awal | - | - | - | - | 122.31 |
| 1 | N-1 - N-10 | 1.57 jadi 15.70 | N-1 - N-10 | N-1 - N-13 | 123.29 |
| 2 | N-10 - N-13 | 1.34 jadi 13.40 | tidak ada | tidak ada | 135.35 |
| 3 | N-1 - N-13 | 2.55 jadi 25.50 | N-1 - N-13 | N-13 - N-17 | 147.39 |
| 4 | N-9 - N-13 | 5.38 jadi 53.80 | N-9 - N-13 | N-2 - N-13 | 147.56 |
| 5 | N-2 - N-13 | 5.55 jadi 55.50 | N-2 - N-13 | N-8 - N-19 | 160.44 |
| 6 | N-2 - N-9 | 0.83 jadi 8.30 | tidak ada | tidak ada | 167.91 |

Di event 2 dan 6, struktur MST tidak berubah. Edge yang bobotnya naik tetap menjadi edge penyeberang termurah, jadi yang berubah hanya totalnya.

Snapshot tiap event:

| Event | Snapshot |
| --- | --- |
| 1 | ![Event 1](../../output/snapshot_case_23_tumpahan_cairan_kimia_02.png) |
| 2 | ![Event 2](../../output/snapshot_case_23_tumpahan_cairan_kimia_03.png) |
| 3 | ![Event 3](../../output/snapshot_case_23_tumpahan_cairan_kimia_04.png) |
| 4 | ![Event 4](../../output/snapshot_case_23_tumpahan_cairan_kimia_05.png) |
| 5 | ![Event 5](../../output/snapshot_case_23_tumpahan_cairan_kimia_06.png) |
| 6 | ![Event 6](../../output/snapshot_case_23_tumpahan_cairan_kimia_07.png) |

## 4. MST akhir (setelah tumpahan)

Setelah 6 event, MST tetap berisi 20 edge dengan **total bobot 167.91**. Dibandingkan MST awal, perubahan bersihnya ada dua edge:

- Keluar: N-1 - N-10 dan N-9 - N-13, keduanya ruas tumpahan.
- Masuk: N-13 - N-17 (jalan kolektor jalur barat) dan N-8 - N-19 (Puskesmas Padalarang ke Simpang Rajamandala lewat ruas Rajamandala-Padalarang).

Jalur di dalam MST dari N-1 ke N-21 berubah menjadi N-1, N-18, N-19, N-8, N-5, N-21. Artinya jaringan koordinasi sekarang memutar lewat jalur barat, yaitu Jl. Raya Cikalong Wetan-Cipeundeuy, Simpang Rajamandala, lalu masuk Padalarang.

Dua edge di ruas tumpahan tetap ada di MST: N-10 - N-13 (bobot 13.40) dan N-2 - N-9 (bobot 8.30). Penyebabnya, RSUD Cikalong Wetan (N-10) dan Puskesmas Sumur Bandung (N-9) berada tepat di tepi ruas tumpahan, jadi tidak ada jalan lain untuk mencapainya. Dalam praktik, akses ke dua fasilitas ini harus lewat petugas dengan perlindungan, bukan kendaraan umum.

## 5. Pembuktian: manual vs program

### Kruskal (kondisi normal)

Perhitungan manual ada di [04_kruskal_manual.md](04_kruskal_manual.md).

| Yang dibandingkan | Manual | Program | Hasil |
| --- | --- | --- | --- |
| Jumlah edge MST | 20 | 20 | Sama |
| Daftar 20 edge MST | Tabel di 04_kruskal_manual.md | Bagian "Edge MST awal" di terminal | Sama |
| Total bobot | 122.31 | 122.31 | Sama |
| Jalur N-1 ke N-21 | N-1, N-10, N-13, N-9, N-2, N-16, N-21 | [0, 9, 12, 8, 1, 15, 20] | Sama |

### Subtree Repair (6 event)

Perhitungan manual ada di [05_subtree_repair_manual.md](05_subtree_repair_manual.md).

| Event | Manual: keluar / masuk | Program: keluar / masuk | Total manual | Total program | Hasil |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 - 9 / 0 - 12 | [0, 9] / [0, 12] | 123.29 | 123.29 | Sama |
| 2 | tetap | tidak berubah | 135.35 | 135.35 | Sama |
| 3 | 0 - 12 / 12 - 16 | [0, 12] / [12, 16] | 147.39 | 147.39 | Sama |
| 4 | 8 - 12 / 1 - 12 | [8, 12] / [1, 12] | 147.56 | 147.56 | Sama |
| 5 | 1 - 12 / 7 - 18 | [1, 12] / [7, 18] | 160.44 | 160.44 | Sama |
| 6 | tetap | tidak berubah | 167.91 | 167.91 | Sama |

Daftar 20 edge MST akhir di perhitungan manual juga sama dengan bagian "Edge MST akhir" di terminal, dan jalur dari N-1 ke N-21 sama-sama N-1, N-18, N-19, N-8, N-5, N-21 (program: [0, 17, 18, 7, 4, 20]).

Selain membandingkan hasil akhir, isi subtree S dan daftar edge penyeberang di setiap event juga kami cocokkan dengan log program di `output/output_case_23_tumpahan_cairan_kimia.json` (langkah `SUBTREE_CUT` dan `CANDIDATE_SCAN`), dan semuanya sama.

Kesimpulannya, hasil program sama dengan perhitungan manual, baik untuk Kruskal maupun Subtree Repair.

## 6. Benchmark

Benchmark dijalankan 3 kali untuk tiap algoritma dengan perintah:

```
python -m scripts.run_benchmark cases/scenarios/case_23_tumpahan_cairan_kimia.yaml -a static_kruskal
python -m scripts.run_benchmark cases/scenarios/case_23_tumpahan_cairan_kimia.yaml -a subtree_repair
```

| Algoritma | Percobaan | Steps | Init (ms) | Reroute (ms) |
| --- | --- | --- | --- | --- |
| Kruskal hitung ulang (static_kruskal) | 1 | 257 | 1.5064 | 8.0356 |
| | 2 | 257 | 1.2983 | 7.5238 |
| | 3 | 257 | 1.5513 | 9.1298 |
| | **Rata-rata** | **257** | **1.4520** | **8.2297** |
| Subtree Repair (subtree_repair) | 1 | 62 | 2.3251 | 6.5163 |
| | 2 | 62 | 1.3086 | 6.1745 |
| | 3 | 62 | 1.2983 | 5.5735 |
| | **Rata-rata** | **62** | **1.6440** | **6.0881** |

Steps adalah jumlah langkah yang dicatat algoritma ke log. Fase awal kedua algoritma sama-sama Kruskal dan sama-sama memakai 38 langkah (1 inisialisasi, 36 edge yang diperiksa, dan 1 penutup). Jadi untuk menangani 6 event, Kruskal hitung ulang memakai 257 - 38 = **219 langkah**, sedangkan Subtree Repair hanya **24 langkah**.

Perbedaannya terjadi karena Kruskal hitung ulang mengurutkan dan memeriksa ulang ke-40 edge setiap kali ada event. Subtree Repair hanya memotong edge yang berubah, lalu memeriksa edge yang menyeberangi potongan itu. Untuk event yang edge-nya tetap jadi penyeberang termurah (event 2 dan 6), Subtree Repair cukup memperbarui bobot.

Rata-rata waktu reroute Subtree Repair 6.0881 ms, sekitar 26% lebih cepat dibanding Kruskal hitung ulang (8.2297 ms). Selisih waktunya tidak sebesar selisih langkah. Dugaan kami, ini karena graph-nya kecil (21 node, 40 edge), sehingga waktu untuk mencatat log dan menjalankan runner ikut berpengaruh. Waktu init Subtree Repair rata-ratanya sedikit lebih tinggi karena percobaan pertamanya lebih lambat (2.3251 ms). Fase awal kedua algoritma sama, jadi perbedaan ini hanya variasi waktu dari percobaan ke percobaan.

![Benchmark Kruskal percobaan 1](img/benchmark_kruskal_1.jpeg)
![Benchmark Kruskal percobaan 2](img/benchmark_kruskal_2.jpeg)
![Benchmark Kruskal percobaan 3](img/benchmark_kruskal_3.jpeg)
![Benchmark Subtree Repair percobaan 1](img/benchmark_subtree_1.jpeg)
![Benchmark Subtree Repair percobaan 2](img/benchmark_subtree_2.jpeg)
![Benchmark Subtree Repair percobaan 3](img/benchmark_subtree_3.jpeg)
