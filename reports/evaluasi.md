# Evaluasi awal pengelolaan data sampah Berau
30 Desember 2026 • Hasil uji teknis • Belum direviu bersama BPS

## Dasar dan batas kesimpulan
[Peraturan BPS 3 Tahun 2022, lampiran halaman 39](https://jdih.bps.go.id/public/dokumen-hukum/download/eyJpdiI6IlJ3NGE4MGFaVWE0blpHc01nNzYyQWc9PSIsInZhbHVlIjoiWlhobjEyVWhRSWIzV2d2ek1WeCtpdz09IiwibWFjIjoiYTUzYzcwODEwYzBlYzUyMDI5ZmJkYmI1NzBkYzlkMTJkZTg1ZDEyM2MzYzNlMmI0MDVjN2M2NDVjM2ViOTY1MyIsInRhZyI6IiJ9#page=39) mencantumkan 50303 Tingkat Kematangan Pemanfaatan Big Data. Tingkat 3 berkaitan dengan produksi statistik pendukung, tingkat 4 dengan reviu berkala bersama Pembina Data Statistik dan tingkat 5 dengan pemutakhiran untuk meningkatkan kualitas. Validasi kembali instrumen tahun penilaian bersama BPS.

Proyek menghasilkan statistik deskriptif dari agregat administratif web. Otomasi scraping belum membuktikan karakteristik Big Data. SOP ini masih draf. Belum ada bukti pengesahan, reviu bersama atau tindak lanjut yang disahkan. Tidak ada klaim nilai kematangan. Diskusikan kelayakan sumber dengan BPS, termasuk volume, kecepatan perubahan, keragaman dan nilai tambah terhadap data administratif. Jika diperlukan, kaji log penimbangan berfrekuensi tinggi yang diperoleh secara sah.

## Pengujian teramati
- [Pengambilan otomatis pertama](https://github.com/andrewyasin/sampah-berau/commit/b16b60b1230a142d8c9a69c5b6aa67d758f4ed02) berhasil setelah DNS lokal gagal. Sembilan wilayah Kaltim terbaca. Hasil Berau tunggal, 150 ton/hari, 10,86% dan 89,14%, 12 BSU aktif. Jumlah 100%. Perubahan dari tanggal 29 sebesar 0 poin. Enam pemeriksaan ringkasan lolos. Lihat [QA](qa_terbaru.md) dan [log](log_pengambilan.csv).
- Tabel nasional terbaca 522 baris termasuk 12 tanpa nama wilayah pada peninjauan web. Hindari klaim cakupan lengkap. Jangan memberi peringkat nasional.
- Tabel indikatif 2022–2025 lolos rekonsiliasi pengurangan + penanganan dan persentase terhadap timbulan. Komposisi berjumlah 100%. Periksa kembali kesamaan angka komposisi empat tahun. Sumber sampah selalu 100 ton/hari dan berbeda dari total. Jangan mengganti satuan menjadi persen tanpa bukti.
- Ekspor Data_Fasilitas_BSU_KLHK_2024.xlsx berisi 12 titik. Uji titik dalam poligon dengan batas proyek menempatkan 7 di Tanjung Redeb, 3 di Sambaliung dan 2 di Gunung Tabur. Ini hasil spasial, bukan verifikasi lapangan. Tahun dan sumber geometri batas perlu konfirmasi. Lokasi aktual fasilitas dapat berubah.

## Register tindak lanjut yang diusulkan
| Temuan | Penanggung jawab usulan dan tindakan | Bukti penutupan |
|---|---|---|
| KLH 2024 mencatat 36.273,60 dari 54.568,41 ton atau 66,47%. [Pemkab](https://beraukab.go.id/news/pulau-derawan-menuju-wisata-bebas-sampah-berau-perkuat-sistem-tps-3r) menyebut 67,67% | DLHK memeriksa versi, periode dan penyebut sebelum rilis resmi | Rekonsiliasi tertulis untuk selisih 1,20 poin |
| Beranda KLH mencatat 12 BSU aktif, [media mengutip DLHK](https://portalberau.online/2026/12/07/sampah-berau-capai-156-ton-per-hari-dlhk-pacu-pembentukan-150-bank-sampah/) menyebut 9 | DLHK mencocokkan daftar per unit dan tanggal kegiatan terakhir | Daftar aktif bertanggal |
| TPA Bujangga 2025 mencatat 30.742,49 ton terkelola, capaian kabupaten 9.790,46 ton | DLHK memeriksa perlakuan open dumping dan kriteria pencatatan | Definisi disepakati |
| Luas acuan RTH berubah dari 21.951,71 ke 36.962,38 km² pada 2024–2025 | Walidata meminta penjelasan daratan dan perairan | Metadata wilayah |
| Cakupan riwayat fasilitas belum lengkap | DLHK meminta ekspor per jenis dan tahun serta konfirmasi titik | Berkas sumber dan uji spasial ulang |

Semua tautan pembanding diperiksa 30 Desember 2026. Data beranda 10,86% tidak langsung dibandingkan sebagai tren terhadap seri tahunan. Seluruh isu di atas masih terbuka.

## Pembaruan uji spasial • 30 Desember 2026

Sebanyak 24 ekspor berisi 175 catatan periode 2022–2025. Terdapat 87 catatan sektor informal yang diagregasi per tahun. Dari 88 catatan enam jenis fasilitas lainnya, 85 lolos uji spasial. Ini jumlah catatan fasilitas per tahun, bukan lokasi unik. Tahun 2025 mencakup 43 catatan dengan 40 titik layak peta. Koordinat komposting Long Duhung dan Lesan Dayak berada di luar batas acuan. Koordinat Rumah Kompos Azzura kosong. Ketiganya ditahan, mohon verifikasi DLHK. TPA Bujangga kini terpetakan berdasarkan ekspor resmi. Lihat [manifest](ekspor.csv) untuk URL, tanggal dan hash berkas.

## Data pelengkap DLHK

Pratinjau publik dibaca pada 30 Desember 2026. [13 indikator daerah](../docs/data/dlhk.csv) memiliki sumber per baris. DLHK menulis 136,44 m³/hari pada 2022 sedangkan KLH menulis 136,44 ton/hari. Minta konfirmasi unit sebelum konversi. Sebagian pratinjau XLSX tidak menampilkan angka. Satu titik RTH 2024 dapat dibaca. Data ini tidak menunjukkan cakupan spasial lengkap.
