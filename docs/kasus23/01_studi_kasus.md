# 01. Studi Kasus: Tumpahan Cairan Kimia di Jalan Raya Purwakarta-Padalarang

Kelompok Kelas C (NIM 076, 077, 091, 092), Kasus 23: Tumpahan Cairan, kategori Minimum Spanning Tree (MST).

## Latar belakang pemilihan kasus

Kasus awal kami adalah tumpahan cat di Tol Cipularang KM 75B. Kasus itu kami ganti karena di jalan tol, setelah kendaraan masuk, jalur alternatifnya hanya satu, sehingga tidak cocok dimodelkan sebagai MST. Sesuai arahan dosen, kami memilih kasus di jalan arteri yang punya banyak jalur alternatif, yaitu Jalan Raya Purwakarta-Padalarang di Kabupaten Bandung Barat (KBB).

## Informasi kejadian

| Unsur | Isi |
| --- | --- |
| Tempat | Jalan Raya Purwakarta-Padalarang, sepanjang Cikalong Wetan sampai Cikamuning/Padalarang, Kabupaten Bandung Barat |
| Waktu | Selasa, 24 Desember 2024, pagi hari |
| Objek | Cairan caustic soda atau soda api (NaOH 48%) dari truk tangki D 9475 AF berkapasitas 20 ton, tumpah sekitar 8 km di badan jalan |
| Subjek | Sopir truk tangki, pengendara (104 orang luka, sekitar 200 kendaraan rusak), Polsek Padalarang, Polres Cimahi, Tim Gegana Polda Jabar, Puslabfor Polri, DLH KBB, dan perusahaan pemilik muatan |

## Kronologi singkat

Truk tangki yang melaju dari arah Purwakarta menuju Bandung mengalami kebocoran, sehingga cairan soda api membasahi badan jalan dari Cikalong Wetan sampai Padalarang. Ratusan sepeda motor mogok, dan banyak pengendara mengeluh kulit panas dan gatal karena terkena cipratan. Korban luka berat dirujuk ke RSUD Cikalong Wetan.

Polres Cimahi kemudian meminta bantuan Puslabfor Bareskrim Polri untuk menyelidiki kebocoran, sementara Tim Gegana Polda Jabar mengambil sampel zat yang tersisa di truk dan di jalan. DLH KBB memastikan cairan tersebut adalah caustic soda liquid. Proses ganti rugi kepada korban berlangsung sampai awal Januari 2025 di kantor Unit Gakkum Satlantas Polres Cimahi di Cikamuning.

## Kenapa kasus ini cocok untuk MST

Penanganan kasus ini melibatkan banyak instansi yang lokasinya berjauhan, dari Cikalong Wetan, Padalarang, sampai Cimahi dan Bandung. Di saat yang sama, jalan utama yang menghubungkan mereka justru tertutup tumpahan. Pertanyaan yang ingin kami jawab adalah: jaringan jalan mana yang menghubungkan semua titik penting dengan total bobot jalan terkecil, dan bagaimana jaringan itu diperbaiki saat ruas tumpahan ditutup. Pertanyaan pertama dijawab dengan algoritma Kruskal, pertanyaan kedua dengan Subtree Repair.

## Sumber berita

1. detikJabar, "Kronologi Cairan Kimia Tumpah Sebabkan Kendaraan Rusak-Kulit Gatal", 24 Desember 2024. https://www.detik.com/jabar/berita/d-7701865/kronologi-cairan-kimia-tumpah-sebabkan-kendaraan-rusak-kulit-gatal
2. detikJabar, "Malapetaka 24 Desember: Saat Soda Api Banjiri Jalanan Purwakarta-Padalarang", 29 Desember 2024. https://www.detik.com/jabar/berita/d-7707911/malapetaka-24-desember-saat-soda-api-banjiri-jalanan-purwakarta-padalarang
3. detikJabar, "Puslabfor Polri Dikerahkan Telisik Cairan Kimia Tumpah di Jalanan KBB", 28 Desember 2024. https://www.detik.com/jabar/berita/d-7707401/puslabfor-polri-dikerahkan-telisik-cairan-kimia-tumpah-di-jalanan-kbb
4. detikJabar, "Babak Baru Insiden Tumpahan Cairan Kimia di Bandung Barat", 3 Januari 2025. https://www.detik.com/jabar/berita/d-7714659/babak-baru-insiden-tumpahan-cairan-kimia-di-bandung-barat
5. Kompas TV, "100 Orang Lebih Luka Ringan dan 4 Dirawat Diduga Terdampak Tumpahan Cairan Kimia di Bandung Barat", 25 Desember 2024. https://www.kompas.tv/regional/562450/100-orang-lebih-luka-ringan-dan-4-dirawat-diduga-terdampak-tumpahan-cairan-kimia-di-bandung-barat
6. GridOto, "Kronologi Soda Api Merusak Ratusan Motor dan Mobil di Jalan Bandung Barat". https://www.gridoto.com/amp/224197872/kronologi-soda-api-merusak-ratusan-motor-dan-mobil-di-jalan-bandung-barat-tangan-pengendara-gatal-gatal
7. detikOto, "Ngeri Banget Cairan Kimia Tumpah di KBB, Ini yang Harus Dilakukan Pengendara", 27 Desember 2024. https://oto.detik.com/tips-and-tricks/d-7706045/ngeri-banget-cairan-kimia-tumpah-di-kbb-ini-yang-harus-dilakukan-pengendara
8. Tribratanews Polda Jabar, laporan Tim Gegana Sat Brimob Polda Jabar. https://tribratanews.jabar.polri.go.id/?p=10037
9. Akurat, "DPR akan Minta Keterangan DLH dan CV Yasindo Soal Tumpahan Bahan Kimia di Bandung Barat". https://akurat.co/daerah/774927/dpr-akan-minta-keterangan-dlh-dan-cv-yasindo-soal-tumpahan-bahan-kimia-di-bandung-barat
10. iNews, "Jumlah Pengendara Korban Tumpahan Cairan Berbahaya di Bandung Barat Terus Bertambah", 25 Desember 2024. https://www.inews.id/regional/jabar/jumlah-pengendara-korban-tumpahan-cairan-berbahaya-di-bandung-barat-terus-bertambah
