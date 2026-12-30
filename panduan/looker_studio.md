# Sumber dan tampilan

Google Sheets memuat Sheet1 dengan formula di A1:

`=IMPORTDATA("https://raw.githubusercontent.com/andrewyasin/sampah-berau/main/docs/data/sipsn_berau.csv")`

Format kolom A sebagai tanggal. Gunakan konektor Google Sheets dengan baris pertama sebagai nama kolom. Batasi akses edit pada pengelola. Jangan menjumlahkan persentase atau timbulan harian lintas tanggal. Untuk kartu pilih tanggal paling akhir dan agregasi maksimum per tanggal. Sumber ini menyimpan riwayat, bukan hasil pengukuran setiap hari.

Tampilan interaktif GitHub Pages membaca docs/data.js yang dibuat oleh scripts/build.py dari CSV dan batas kecamatan. Komponen URL Embed Data Studio menggunakan https://andrewyasin.github.io/sampah-berau/index.html bila diizinkan editor. Jika validasi sematan gagal, buka GitHub Pages secara langsung. Pastikan laporan bisa dibuka pembaca sebelum menyebarkan tautannya. Periksa tanggal pengambilan setelah penyegaran. Frekuensi pembaruan Sheets dan cache laporan bisa berbeda dari GitHub.
