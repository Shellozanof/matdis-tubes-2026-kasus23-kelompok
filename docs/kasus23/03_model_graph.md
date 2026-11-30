# 03. Model Graph dan Pembobotan

## Gambaran model

Kami memodelkan jaringan jalan di sekitar lokasi tumpahan sebagai graph tak berarah berbobot G = (V, E). Node adalah titik penting: lokasi kejadian, instansi penanganan, fasilitas kesehatan, persimpangan jalur alternatif, dan tujuan. Edge adalah ruas jalan yang menghubungkan dua node secara langsung.

MST dari graph ini kami artikan sebagai jaringan jalur koordinasi penanganan. Semua titik tetap terhubung, tidak ada jalur ganda (cycle), dan total bobot jalannya sekecil mungkin. Graph berisi 21 node dan 40 edge, dan seluruh datanya ada di file `cases/scenarios/case_23_tumpahan_cairan_kimia.yaml`.

## Node (21 node)

Node N-1 sampai N-11 dan N-21 berasal dari peta Google My Maps kelompok. Titik ALT1 sampai ALT9 (N-12 sampai N-20) kami pindahkan ke persimpangan jalan yang sebenarnya di jalur alternatif. Di peta awal, titik ALT menumpuk di jalan utama yang terkena tumpahan (ALT1 sampai ALT3 berada di satu simpang yang sama, sedangkan ALT8 dan ALT9 hampir berimpit), sehingga tidak bisa menjadi jalur alternatif saat ruas itu ditutup. Kolom id adalah nomor node di file YAML.

| id | Node | Kategori | Keterangan | Lat | Lon |
| --- | --- | --- | --- | --- | --- |
| 0 | N-1 Kec. Cikalong Wetan | titik kejadian | Titik awal tumpahan: simpang Jl. Raya Cikalong Wetan dan Jl. Raya Cikalong Wetan-Cipeundeuy | -6.73488 | 107.43806 |
| 1 | N-2 Cikamuning | titik kejadian | Titik akhir tumpahan di Jl. Raya Purwakarta-Padalarang (Cikamuning) | -6.78931 | 107.43245 |
| 2 | N-3 Polda Jabar | instansi penanganan | Polda Jawa Barat (Tim Gegana, uji sampel zat kimia) | -6.93706 | 107.70400 |
| 3 | N-4 Polres Cimahi | instansi penanganan | Polres Cimahi (penyelidikan, wilayah hukum KBB) | -6.88517 | 107.55320 |
| 4 | N-5 Polsek Padalarang | instansi penanganan | Polsek Padalarang | -6.83790 | 107.48774 |
| 5 | N-6 Polsek Cikalong Wetan | instansi penanganan | Polsek Cikalong Wetan | -6.74916 | 107.44529 |
| 6 | N-7 RSUD Cibabat | instansi kesehatan | RSUD Cibabat Cimahi (rujukan) | -6.87963 | 107.55042 |
| 7 | N-8 Puskesmas Padalarang | instansi kesehatan | Puskesmas Padalarang | -6.84394 | 107.48618 |
| 8 | N-9 Puskesmas Sumur Bandung | instansi kesehatan | Puskesmas Sumur Bandung (di tepi ruas tumpahan) | -6.78501 | 107.43421 |
| 9 | N-10 RSUD Cikalong Wetan | instansi kesehatan | RSUD Cikalong Wetan (rujukan korban luka bakar) | -6.74369 | 107.44493 |
| 10 | N-11 DLH KBB | instansi lain | Dinas Lingkungan Hidup Kab. Bandung Barat | -6.84269 | 107.51213 |
| 11 | N-12 ALT1 Simpang Utara | persimpangan | Simpang jalan arteri dengan jalan kolektor arah timur laut | -6.71954 | 107.44847 |
| 12 | N-13 ALT2 Simpang Tengah | persimpangan | Simpang jalan arteri dengan jalan kolektor timur-barat (di tengah ruas tumpahan) | -6.75283 | 107.44384 |
| 13 | N-14 ALT3 Simpang Timur | persimpangan | Simpang jalan kolektor jalur alternatif timur | -6.74754 | 107.49676 |
| 14 | N-15 ALT4 Simpang Timur Laut | persimpangan | Simpang jalan kolektor timur laut | -6.73377 | 107.49829 |
| 15 | N-16 ALT5 Simpang Selatan | persimpangan | Ujung jalur alternatif timur yang bertemu lagi dengan jalan arteri | -6.80990 | 107.46472 |
| 16 | N-17 ALT6 Simpang Barat | persimpangan | Simpang jalan kolektor jalur alternatif barat | -6.76395 | 107.40185 |
| 17 | N-18 ALT7 Simpang Cipeundeuy | persimpangan | Simpang Jl. Ciburahol-Cipeundeuy dengan jalan kolektor | -6.76313 | 107.35900 |
| 18 | N-19 ALT8 Simpang Rajamandala | persimpangan | Simpang Jl. Raya Rajamandala dengan jalan dari arah Cipeundeuy | -6.83289 | 107.34789 |
| 19 | N-20 ALT9 Simpang Padalarang | persimpangan | Simpang Jl. Cihaliwung dan Jl. Gedong Lima, Padalarang | -6.84273 | 107.49653 |
| 20 | N-21 GT Cikamuning | tujuan | Gerbang Tol Cikamuning (tujuan) | -6.81770 | 107.47510 |

## Cara menentukan edge

Data jalan kami ambil dari OpenStreetMap (OSM) lewat Overpass API (snapshot 29 November 2026). Aturannya:

1. Setiap node ditempelkan ke titik jalan terdekat. Untuk gedung (polsek, puskesmas, RSUD, DLH), sambungan dari gedung ke jalan dihitung sebagai akses lokal.
2. Dua node dijadikan edge hanya kalau rute jalan di antara keduanya tidak melewati node lain. Jadi setiap edge mewakili ruas jalan yang menghubungkan dua node secara langsung.
3. Rute yang mirip dengan lewat satu persimpangan lain dibuang, supaya graph tidak penuh edge kembar.

Hasilnya 40 edge, dan graph-nya terhubung (connected).

## Pembobotan

Bobot satu edge adalah jumlah panjang tiap potongan jalan (km) dikali faktor kelas jalannya:

**bobot = jumlah (panjang potongan jalan dalam km x faktor kelas jalan)**

Panjang tiap potongan jalan berasal dari data OSM. Faktor kelas jalan kami turunkan dari waktu tempuh. Yang ingin diperkecil oleh MST adalah biaya tempuh, dan waktu tempuh sama dengan jarak dibagi kecepatan. Untuk kecepatan, kami mengacu pada Peraturan Pemerintah Nomor 34 Tahun 2006 tentang Jalan, yang menetapkan kecepatan rencana paling rendah dan lebar badan jalan paling sedikit untuk tiap fungsi jalan.

| Fungsi jalan | Pasal PP 34/2006 | Kecepatan rencana paling rendah | Lebar badan jalan paling sedikit | 60 / kecepatan |
| --- | --- | --- | --- | --- |
| Arteri primer | 13 ayat (1) | 60 km/jam | 11 m | 1 |
| Kolektor primer | 14 ayat (1) | 40 km/jam | 9 m | 1,5 |
| Lokal primer | 15 ayat (1) | 20 km/jam | 7,5 m | 3 |
| Lingkungan primer | 16 ayat (1) | 15 km/jam | 6,5 m | 4 |

Semakin sempit jalannya, semakin rendah kecepatan rencananya, sehingga satu kilometer butuh waktu lebih lama. Kalau arteri dijadikan patokan, perbandingan waktunya 1 : 1,5 : 3 : 4. Angka ini kami sederhanakan menjadi tiga faktor bilangan bulat:

| Faktor | Kelas jalan (OSM) | Fungsi jalan acuan | Contoh di kasus ini |
| --- | --- | --- | --- |
| 1 | Arteri nasional (trunk) dan primer (primary) | Arteri primer, 60 km/jam | Jl. Raya Purwakarta-Padalarang, Jl. Raya Cikalong Wetan-Cipeundeuy |
| 2 | Sekunder (secondary) dan kolektor (tertiary) | Kolektor primer, 40 km/jam (1,5 dibulatkan ke 2) | Jl. Gedong Lima, jalur alternatif timur dan barat |
| 3 | Jalan desa (unclassified) dan akses lokal ke gedung | Lokal dan lingkungan primer, 20 dan 15 km/jam (3 dan 4 disatukan ke 3) | Jalan penghubung antar desa, jalan masuk ke puskesmas |

Kelas tiap potongan jalan kami ambil dari tag OSM. Menurut panduan tag OSM Indonesia, trunk adalah jalan nasional dengan fungsi arteri primer, primary adalah jalan provinsi, dan secondary adalah jalan kabupaten.

Asumsi penyederhanaan yang kami pakai:

1. Faktor memakai kecepatan rencana minimum dari peraturan. Kami tidak punya data kemacetan pada jam kejadian, jadi bobot bersifat statis.
2. Angka 1,5 dibulatkan ke 2, dan jalan lokal serta lingkungan (3 dan 4) disatukan di faktor 3, supaya hitungan manual tetap memakai bilangan bulat.
3. Jalan primary (jalan provinsi) dimasukkan ke faktor 1 dan tertiary ke faktor 2, mengikuti tag OSM. Status resmi jalan di lapangan bisa berbeda dengan tag OSM.
4. Data OSM diambil pada 29 November 2026, sedangkan kejadiannya Desember 2024. Jaringan jalan kami anggap tidak berubah.
5. Semua jalan dianggap dua arah.

Sumber: PP Nomor 34 Tahun 2006 tentang Jalan (https://peraturan.go.id/files/pp34-2006.pdf) dan panduan tag OSM Indonesia (https://wiki.openstreetmap.org/wiki/Id:Tag:highway=trunk).

Contoh hitungan edge N-1 - N-17 (jalur barat): 1.60 km jalan primer x 1 + 5.07 km kolektor x 2 + 1.33 km jalan desa x 3 = 1.60 + 10.14 + 3.99 = **15.73**.

Sebagai pengecekan, ruas N-1 sampai N-2 di jalan arteri panjangnya 2.55 + 5.55 = 8.10 km. Angka ini cocok dengan berita yang menyebut tumpahan sepanjang sekitar 8 km.

## Daftar edge (40 edge)

Edge bertanda (tumpahan) adalah ruas yang ikut terkena tumpahan soda api.

| No | Edge (id YAML) | Edge (nama) | Jalan yang dilewati | Panjang (km) | Hitungan bobot (km x faktor) | Bobot |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 - 9 | N-1 - N-10 (tumpahan) | Jalan Cikalong | 1.45 | 1.39x1 (arteri) + 0.06x3 (akses) | 1.57 |
| 2 | 0 - 11 | N-1 - N-12 | Jalan Raya Cikalong Wetan | 2.39 | 2.39x1 (arteri) | 2.39 |
| 3 | 0 - 12 | N-1 - N-13 (tumpahan) | Jalan Cikalong | 2.55 | 2.55x1 (arteri) | 2.55 |
| 4 | 0 - 16 | N-1 - N-17 | Jalan Raya Cikalong Wetan-Cipeundeuy lalu jalan kolektor | 8.00 | 1.60x1 (primer) + 5.07x2 (kolektor) + 1.33x3 (desa) | 15.73 |
| 5 | 0 - 17 | N-1 - N-18 | Jalan Raya Cikalong Wetan-Cipeundeuy | 13.86 | 13.86x1 (primer) | 13.86 |
| 6 | 1 - 8 | N-2 - N-9 (tumpahan) | Jalan Purwakarta–Cisomang–Padalarang | 0.61 | 0.50x1 (arteri) + 0.11x3 (akses) | 0.83 |
| 7 | 1 - 12 | N-2 - N-13 (tumpahan) | Jalan Purwakarta–Cisomang–Padalarang | 5.55 | 5.55x1 (arteri) | 5.55 |
| 8 | 1 - 15 | N-2 - N-16 | Jalan Purwakarta–Cisomang–Padalarang | 5.20 | 5.20x1 (arteri) | 5.20 |
| 9 | 1 - 18 | N-2 - N-19 | jalan desa lalu Jalan Orion (ruas Rajamandala-Padalarang) | 17.08 | 8.61x1 (arteri) + 8.47x3 (desa) | 34.02 |
| 10 | 2 - 3 | N-3 - N-4 | Jalan Soekarno-Hatta | 21.19 | 20.84x1 (arteri) + 0.13x2 (sekunder) + 0.22x3 (akses) | 21.76 |
| 11 | 2 - 6 | N-3 - N-7 | Jalan Soekarno-Hatta | 21.99 | 21.58x1 (arteri) + 0.13x2 (sekunder) + 0.28x3 (akses) | 22.68 |
| 12 | 2 - 19 | N-3 - N-20 | Jalan Soekarno-Hatta | 30.08 | 29.83x1 (arteri) + 0.13x2 (sekunder) + 0.12x3 (akses) | 30.45 |
| 13 | 3 - 6 | N-4 - N-7 | Jalan Jend. H. Amir Machmud | 0.99 | 0.74x1 (arteri) + 0.25x3 (akses) | 1.49 |
| 14 | 3 - 7 | N-4 - N-8 | Jalan Jend. H. Amir Machmud | 9.72 | 9.51x1 (arteri) + 0.21x3 (akses) | 10.14 |
| 15 | 3 - 19 | N-4 - N-20 | Jalan Jend. H. Amir Machmud | 9.09 | 8.99x1 (arteri) + 0.10x3 (akses) | 9.29 |
| 16 | 4 - 7 | N-5 - N-8 | Jalan Raya Purwakarta | 1.32 | 0.94x1 (arteri) + 0.38x3 (akses) | 2.08 |
| 17 | 4 - 18 | N-5 - N-19 | Jalan Orion (ruas Rajamandala-Padalarang) | 19.07 | 18.81x1 (arteri) + 0.26x3 (akses) | 19.59 |
| 18 | 4 - 19 | N-5 - N-20 | Jalan Cihaliwung | 1.39 | 1.13x1 (arteri) + 0.26x3 (akses) | 1.91 |
| 19 | 4 - 20 | N-5 - N-21 | Jalan Purwakarta–Cisomang–Padalarang | 2.95 | 2.69x1 (arteri) + 0.26x3 (akses) | 3.47 |
| 20 | 5 - 12 | N-6 - N-13 | Jalan Cikalong | 0.57 | 0.01x1 (arteri) + 0.56x3 (akses) | 1.69 |
| 21 | 6 - 7 | N-7 - N-8 | Jalan Jend. H. Amir Machmud | 9.03 | 8.76x1 (arteri) + 0.27x3 (akses) | 9.57 |
| 22 | 6 - 19 | N-7 - N-20 | Jalan Jend. H. Amir Machmud | 8.40 | 8.25x1 (arteri) + 0.15x3 (akses) | 8.70 |
| 23 | 7 - 18 | N-8 - N-19 | Jalan Orion (ruas Rajamandala-Padalarang) | 18.19 | 18.07x1 (arteri) + 0.12x3 (akses) | 18.43 |
| 24 | 7 - 19 | N-8 - N-20 | Jalan Gedong Lima | 1.81 | 0.84x1 (arteri) + 0.85x2 (sekunder) + 0.12x3 (akses) | 2.90 |
| 25 | 7 - 20 | N-8 - N-21 | Jalan Purwakarta–Cisomang–Padalarang | 3.76 | 3.64x1 (arteri) + 0.12x3 (akses) | 4.00 |
| 26 | 8 - 12 | N-9 - N-13 (tumpahan) | Jalan Purwakarta–Cisomang–Padalarang | 5.16 | 5.05x1 (arteri) + 0.11x3 (akses) | 5.38 |
| 27 | 9 - 12 | N-10 - N-13 (tumpahan) | Jalan Cikalong | 1.22 | 1.16x1 (arteri) + 0.06x3 (akses) | 1.34 |
| 28 | 10 - 19 | N-11 - N-20 | Jalan Ciloa Pasirhalang | 2.62 | 0.27x1 (arteri) + 1.73x1 (primer) + 0.62x3 (akses) | 3.86 |
| 29 | 11 - 13 | N-12 - N-14 | (jalan kolektor tanpa nama di OSM) | 8.49 | 8.49x2 (kolektor) | 16.98 |
| 30 | 11 - 14 | N-12 - N-15 | (jalan kolektor tanpa nama di OSM) | 7.42 | 5.21x2 (kolektor) + 2.21x3 (desa) | 17.05 |
| 31 | 12 - 13 | N-13 - N-14 | (jalan kolektor tanpa nama di OSM) | 9.45 | 9.45x2 (kolektor) | 18.90 |
| 32 | 12 - 16 | N-13 - N-17 | (jalan kolektor tanpa nama di OSM) | 7.30 | 0.01x1 (arteri) + 7.29x2 (kolektor) | 14.59 |
| 33 | 13 - 14 | N-14 - N-15 | (jalan kolektor tanpa nama di OSM) | 2.73 | 2.73x2 (kolektor) | 5.46 |
| 34 | 13 - 15 | N-14 - N-16 | (jalan kolektor tanpa nama di OSM) | 12.53 | 10.93x2 (kolektor) + 1.60x3 (desa) | 26.66 |
| 35 | 15 - 20 | N-16 - N-21 | Jalan Purwakarta–Cisomang–Padalarang | 1.45 | 1.45x1 (arteri) | 1.45 |
| 36 | 16 - 17 | N-17 - N-18 | (jalan kolektor tanpa nama di OSM) | 6.03 | 6.03x2 (kolektor) | 12.06 |
| 37 | 17 - 18 | N-18 - N-19 | Ciburahol - Cipeundeuy | 10.83 | 10.83x1 (primer) | 10.83 |
| 38 | 18 - 19 | N-19 - N-20 | Jalan Orion (ruas Rajamandala-Padalarang) | 19.94 | 19.94x1 (arteri) | 19.94 |
| 39 | 18 - 20 | N-19 - N-21 | Jalan Orion (ruas Rajamandala-Padalarang) | 21.51 | 21.51x1 (arteri) | 21.51 |
| 40 | 19 - 20 | N-20 - N-21 | Jalan Purwakarta–Cisomang–Padalarang | 3.81 | 3.81x1 (arteri) | 3.81 |

## Event tumpahan

Saat tumpahan terjadi, ruas jalan arteri dari N-1 (Cikalong Wetan) sampai N-2 (Cikamuning) ditutup untuk netralisasi. Edge di ruas itu tidak kami hapus, karena petugas masih bisa lewat kalau terpaksa, misalnya untuk menjangkau RSUD Cikalong Wetan yang ada di tepi ruas tersebut. Bobotnya kami kali 10, sehingga ruas ini menjadi pilihan paling akhir dalam MST.

Di file YAML, event ini ditulis sebagai 6 event `DYNAMIC_EDGE_WEIGHT`, satu event per edge, berurutan sepanjang ruas tumpahan:

| Event | Edge (id) | Edge (nama) | Bobot lama | Bobot baru |
| --- | --- | --- | --- | --- |
| 1 | 0 - 9 | N-1 - N-10 | 1.57 | 15.70 |
| 2 | 9 - 12 | N-10 - N-13 | 1.34 | 13.40 |
| 3 | 0 - 12 | N-1 - N-13 | 2.55 | 25.50 |
| 4 | 8 - 12 | N-9 - N-13 | 5.38 | 53.80 |
| 5 | 1 - 12 | N-2 - N-13 | 5.55 | 55.50 |
| 6 | 1 - 8 | N-2 - N-9 | 0.83 | 8.30 |

