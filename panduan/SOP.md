# Draf SOP pengolahan statistik persampahan Berau
Versi 1.0 • 30 Desember 2026 • Diskominfo Kabupaten Berau • Belum disahkan

## Ruang lingkup dan peran
Walidata mengelola pengambilan, pemeriksaan, penyajian dan arsip. DLHK diminta memeriksa definisi, periode serta fasilitas. Pembina Data Statistik diundang dalam evaluasi berkala. Penanggung jawab dan tanggal pemberlakuan ditetapkan saat pengesahan.

1. **Ambil data.** Setiap Senin pukul 06.17 WITA, jalankan alur pada README. Ambil hanya tabel publik https://sampahnasional.kemenlh.go.id/. Simpan tanggal WITA, URL, jumlah daerah dan SHA-256 HTML. Berhenti jika akses gagal, kolom berubah atau Berau tidak tunggal. Jangan mengisi nilai kosong dengan nol.
2. **Periksa sumber indikatif.** Setiap rilis baru, buka https://sampahnasional.kemenlh.go.id/portal-indikatif/. Pilih tahun, Kalimantan Timur dan Kab. Berau. Tunggu hingga tahun dan wilayah pada baris sama dengan pilihan. Unduh Excel atau salin tabel. Arsipkan bukti mentah di penyimpanan internal, catat URL, versi, tanggal akses dan satuan. Pisahkan data indikatif dari ringkasan nasional. Cocokkan kedua pembaca untuk transkripsi dan simpan persetujuan.
3. **Normalisasi.** Konversi desimal Indonesia menjadi titik dalam CSV UTF-8. Bedakan ton/hari, ton/tahun dan kg/tahun. Jangan menggabungkan angka fasilitas dan capaian. Lindungi informasi pribadi. Gunakan hanya koordinat fasilitas dari sumber publik. Susunan GeoJSON adalah bujur lalu lintang. Tandai titik di luar batas atau tumpang tindih untuk tinjauan dan tahan publikasi titik bermasalah.
4. **Uji.** Jalankan validate.py dan build.py. Periksa persentase 0–100, jumlah 100 ±0,1 poin, timbulan positif, keunikan, isian wajib, penjumlahan capaian, komposisi, jumlah kecamatan dan kecocokan koordinat. Umur di atas 8 hari atau perubahan lebih dari 10 poin adalah peringatan. Tinjau manual perbedaan satuan, perubahan cakupan dan nilai berulang antartahun.
5. **Tangani kegagalan.** Jangan mengganti hasil terakhir yang lolos bila uji kritis gagal. Periksa log Actions, simpan bukti, buka catatan masalah beserta PIC dan tenggat. Minta klarifikasi DLHK bila definisi atau status tidak jelas. Uji perbaikan di cabang terpisah. Jika salah terbit, pulihkan revisi yang telah diverifikasi melalui revert dan periksa kembali tampilan.
6. **Terbitkan dan tinjau.** Periksa GitHub Pages, tanggal di Sheet serta tampilan Data Studio. Setiap perubahan data indikatif memerlukan build ulang. Akses Portal Satu Data Berau terbatas pada membaca. Setiap triwulan usulkan reviu bersama BPS dan DLHK, arsipkan undangan, daftar hadir, notula, laporan QA, rekomendasi, bukti tindak lanjut dan hasil uji ulang.

## Register yang harus diisi saat reviu
Tanggal | PIC | revisi | indikator | masalah | tindakan | tenggat | hasil uji ulang | persetujuan

Pengesahan, berita acara dan keputusan kelayakan menjadi kewenangan instansi.
