# Pengelolaan Sampah Kabupaten Berau

[Buka dashboard](https://andrewyasin.github.io/sampah-berau/) · [Laporan Data Studio](https://datastudio.google.com/reporting/7fb58292-e564-4a06-8c1c-169b30547f17/page/tUBGG) · [SOP](panduan/SOP.md) · [Evaluasi teknis](reports/evaluasi.md)

Gunakan Ringkasan untuk membaca kondisi pada tanggal pengambilan. Tren Tahunan memakai tahun capaian terbaru untuk kartu. Grafik dan tabel tetap memperlihatkan seluruh seri. Buka tombol komposisi untuk data tambahan. Perbandingan Wilayah hanya memakai entri tidak kosong dalam tabel beranda yang sama. Rata-rata sederhana mencakup nilai nol. Pada Peta & fasilitas, pilih tahun, jenis dan nama fasilitas untuk melihat koordinat dan volume. Sumber & Metodologi memuat data pelengkap DLHK, CSV dan tautan KLH.

## Menjalankan

Gunakan Python 3.12 di akar repositori. Untuk membaca hasil terakhir tanpa akses internet, buka docs/index.html setelah mengekstrak seluruh folder.

```sh
python -m pip install -r requirements.txt
python tests/test_scrape.py
python scripts/scrape_sipsn.py
python scripts/validate.py
python scripts/build.py
python -m http.server 8000 --directory docs
```

Buka http://localhost:8000/. Gunakan salinan kerja untuk pengujian. Opsi berkas HTML pada scraper hanya untuk pengujian terpisah karena skrip menggunakan tanggal eksekusi.

Actions → Perbarui data SIPSN → Run workflow. Jadwal Senin 06.17 WITA. Akses tulis hanya untuk menyimpan hasil setelah pemeriksaan. Beranda KLH menghasilkan CSV Berau dan daerah Kaltim yang tersedia. Jika pengambilan gagal, hasil sebelumnya tetap tampil. Lihat reports/log_pengambilan.csv untuk hash dan reports/qa_terbaru.md untuk hasil terkini. Dua pengambilan sehari dapat menghasilkan dua log, tetapi satu data per wilayah per tanggal.

Tabel indikatif dan fasilitas merupakan ekstraksi tersendiri, diperbarui dengan prosedur manual. Sumber dan tanggal ada di setiap baris. Batas disederhanakan dari [arsip acuan](https://github.com/Alf-Anas/batas-administrasi-indonesia) menurut paket awal. Tanggal ekstraksi asal belum tersedia. Konfirmasikan lisensi dan edisi sebelum dipakai sebagai batas resmi.

## Pemetaan [profil Sains Data UPN Veteran Jawa Timur](https://sada.upnjatim.ac.id/profil-lulusan/)

| Profil | Implementasi |
|---|---|
| Data Analyst | Persentase, volume harian, perbandingan daerah serta tahun |
| Data Scientist | Rekonsiliasi lintas tabel dan uji lokasi titik dalam poligon |
| Data Engineer | Scraping berkala, riwayat, hash, CSV, GeoJSON, impor Google Sheets |
| Intelligent System Developer | Aturan penolakan data kritis dan peringatan perubahan lebih dari 10 poin persentase |
| Machine Learning Engineer | Evaluasi kesiapan data saja. Empat tahun dan perbedaan definisi belum mendukung model prediktif |
| Akademisi | Metode terbuka, pengujian, keterbatasan dan bukti yang dapat ditelusuri |

Tidak ada koneksi tulis ke Portal Satu Data Berau.

## Impor fasilitas

Untuk mereproduksi edisi awal, tempatkan ekspor Berau sesuai reports/ekspor.csv dalam satu folder privat. Instal openpyxl. Jalankan `python scripts/fasilitas.py folder_arsip 2026-12-30` pada salinan kerja kemudian `python scripts/build.py`. Gunakan tanggal pengambilan sebenarnya setiap kali mengimpor satu batch lengkap. Jangan mencampur tanggal. Importir membangun ulang tabel sehingga pastikan arsip lengkap dan bandingkan jumlah per tahun sebelum penggabungan. Jangan unggah berkas mentah sektor informal. Sumber peta terkini adalah fasilitas.csv dan fasilitas.geojson. Berkas bsu.csv serta bsu.geojson khusus contoh validasi tahun 2024. Logo Pemkab dan Satu Data berasal dari arsip lokal. Logo KLH diambil dari laman indikatif 30 Desember 2026.

## Penyegaran

Saat halaman dibuka dan setiap jam selama terbuka, tampilan memeriksa ringkasan.json di main dan mempertahankan hasil lokal jika jaringan gagal. Pengambilan di KLH tetap mingguan. Google Sheets membaca CSV ringkasan. Visual utama Data Studio memakai URL Embed halaman interaktif, bukan grafik native dari Sheet. Laporan dapat dilihat siapa saja dengan tautan. Data DLHK dibaca dari pratinjau tanpa perubahan portal.

## Tampilan dan pemeriksaan

Lima tampilan berada di docs/index.html dengan satu menu agar pengguna tidak berpindah antarsematan. Gunakan URL index.html?embed=1 untuk komponen URL Embed. Google dapat meminta persetujuan interaksi. Pilih Proceed hanya setelah memeriksa alamat GitHub Pages. Untuk layar kecil gunakan tautan dashboard mandiri. Perubahan Sheet tidak mengubah visual sematan.

Waktu pengambilan dan pemeriksaan beranda dalam WITA dicatat oleh Actions di ringkasan.json. Waktu muat adalah waktu browser membuka visual. Periksa hasil kerja di tab Actions jika tanggal tidak berubah. Jika pekerjaan gagal, langkah git push tidak berjalan. Jangan menjalankan Python dengan opsi -O karena uji menggunakan assert. Untuk pembaruan manual, pertahankan semua tahun lama dan jalankan validasi sebelum mengganti data.js. Uji kelima menu, filter, tautan dan kecocokan angka dengan CSV sebelum merilis.

