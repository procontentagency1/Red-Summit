# Rencana Red Summit

Belum dikerjakan kecuali disebut lain. Urutan dari atas ke bawah.

## Tujuan
- Di HP: grafis setara game PS3 yang bagus, stabil 30 fps. Di laptop/PC: setelan lebih tinggi.
- Tetap jalan di browser.
- Open world yang saling terhubung, tanpa gerbang dan tanpa layar loading.
- Lebih seru dari sekadar simulasi lumpur: selalu ada alasan untuk jalan lagi.

## Posisi sekarang
- Cara baru menggambar tanah terukur di HP Android: 19-21 fps jadi 28-30 fps (di jalur lumpur hutan).
- Perbaikan fisika sudah dipasang, fisika tetap sama persis, tapi fps-nya belum terukur di HP.
- Jejak ban tajam (pola kembang, alur dalam, jeep ambles di lumpur) sudah dipasang; bebannya belum terukur di HP.

## Tahap
0. SELESAI: alat tes dan skrip pembuat aset ada di `tools/` (lihat tools/README.md).
1. FPS: ukur perbaikan fisika di HP. Paksa game ambil versi terbaru (sekarang bisa telat 10 menit). Speed test lebih teliti: nomor versi, diulang bergantian, waktu hitung dipisah, sendatan dihitung, pindah otomatis ke sungai/desa/ngarai, tombol salin.
   - Ukur beban jejak ban di HP (baris "Without deep tracks"). Kalau berat, hemat dulu (petak lebih kecil atau lebih kasar), jangan langsung dimatikan.
   - Ukur di HP berapa lama fisika dan persiapan gambar makan waktu di prosesor. Kalau besar, pindahkan fisika ke inti lain (Web Worker); kalau kecil, lewati.
2. Pecah kode jadi file kecil per urusan. Tampilan dan perilaku harus sama persis, dibuktikan dengan uji.
3. Satu sudut contoh mutu tinggi (pohon, rumput, rumah, batu, jalan, air), dinilai dengan mata dan Speed test. Dipakai sebagai patokan.
   - Foto tekstur untuk rumah, jembatan, pagar, papan (mulai dari desa awal).
   - Pohon dan semak jauh dari foto utuh; aset foto/pindaian yang gratis dan boleh dipakai; warna diseragamkan.
   - Kompresi tekstur.
4. Kotak balok aset dan resep wilayah, dengan jatah berat per daerah dan pemeriksa otomatis (nyangkut, jalan buntu, jatuh tanpa jalan naik).
5. Pemuatan bertahap di sekitar jeep. Rawa jadi percobaan pertama resep dan disambung ke peta utama.
6. Sebarkan mutu sudut contoh ke semua rute (termasuk tampilan sungai yang baru ada di satu titik).
7. Rute menuju puncak diperpanjang: berkelok, curam, bercabang banyak, semua sempit; makin dekat puncak makin menantang.
8. Wilayah baru: gunung salju (licin, badai), pesisir dan bukit pasir (amblas, pasang laut).

## Prosesor membantu chip grafis
Seperti PS3: prosesor mengurangi kerja chip grafis, bukan menggantikannya.
- Urutan: hapus pekerjaan yang tidak perlu dulu, baru bagi sisanya ke inti lain.
- Prosesor memilih apa yang digambar (yang tertutup atau di belakang kamera dilewati, benda jauh disederhanakan) dan bisa mengerjakan fisika serta gerak debu dan lumpur di inti lain.
- Mewarnai titik gambar tetap tugas chip grafis. Ringankan dengan shader sederhana dan cahaya yang dihitung sebelumnya di komputer.
- HP berbagi panas antara prosesor dan chip grafis: ukur di HP setiap kali, batalkan kalau tidak lebih baik.
- Fisika yang dipindah ke inti lain harus tetap terasa sama, dibuktikan dengan uji.

## Jejak ban, lanjutan (setelah bebannya terukur)
- Rawa ikut dapat jejak baru (sekalian saat rawa disambung, tahap 5).
- Periksa dan rapikan jejak di tanah kering, sungai, dan jembatan.
- Haluskan dinding alur yang masih bergaris kalau dilihat dekat.

## Wilayah
Masing-masing punya desa, watak, penanda yang terlihat dari jauh, dan memberi sesuatu yang dibutuhkan wilayah lain. Misi menyebar, bukan semua ke satu puncak.

## Alasan untuk terus bermain
- Desa tumbuh karena antaran (jembatan diperbaiki, bengkel buka).
- Panggilan radio minta tolong.
- Cuaca dan malam mengubah rute.
- Peta dibuka sendiri, ada yang bisa ditemukan.
- Puncak rahasia sebagai bonus setelah semua desa hidup.

## Ditunda
- Mode balapan.

## Syarat tetap
- Kalau jatuh dari rute, selalu ada jalan untuk naik kembali.
- Fisika jeep tidak berubah kecuali diminta.
- Tidak mengorbankan kualitas visual demi fps.

## Cara kerja: grafis naik, performa ikut dijaga
- Hemat dulu, baru dipakai: tiap peningkatan grafis dibayar dengan penghematan atau masuk dalam jatah berat.
- Diukur sebelum dan sesudah dengan Speed test di HP, di tempat yang sama.
- Kalau fps di HP turun, tidak dipasang sampai diakali.
- Gambar sebelum dan sesudah disandingkan. Kalau tidak jelas lebih bagus, tidak dipasang.
- Satu perubahan besar per rilis, supaya penyebabnya ketahuan kalau ada masalah, dan gampang dikembalikan.

## Catatan optimasi tanah, 28 Desember 2026

Versi acuan a273c23 (20261228.1). Hasil HP lengkap ada di HANDOFF bagian 3. Fisika sudah diukur.
Pemilik ingin beban tanah turun sampai 10× bila memungkinkan dengan tampilan tetap sama. Itu sasaran, belum hasil.
Resolusi, tekstur, pola ban, kedalaman alur, lumpur, fisika dan cara menyetir harus tetap. Minta persetujuan sebelum kode game masuk main.
Pemilik mengizinkan push dokumentasi selama investigasi supaya agen lain bisa melanjutkan.

Eksperimen lokal 20261228.2, belum tayang:
1. Di shader tanah, lewati warna dan normal kering saat md tepat 1 dan lumut saat road tepat 1.
   Jangan ubah rumus campuran atau mengganti TEX. Awasi tepi transisi di GPU Android.
2. Catat batas semua segi empat bekas ban pada peta ownRT, lebihkan 15 cm untuk filter dan sampel tetangga.
   Di luar batas itu lewati pembacaan ownT di shader tanah dan petak detail. Pulihkan batas setelah Speed test.
   Saat mencetak jejak, batasi area tulis dengan scissor dan gambar salinan hanya saat melintasi tepi peta.
3. Di cull(), lewati petak tanah 40 m yang seluruhnya tertutup punggung bukit. Periksa seluruh lebar proyeksi petak
   pada garis grid yang sama untuk dua tingkat detail. Simpan status detail secara terpisah dari visible.
   Ada sembilan titik di sambungan grid dengan beda tinggi >1,8 m. Jika tingkat detail bersebelahan berbeda di sana,
   atau kamera dekat tanah atau sedang mengambil pantulan, kembali ke cara biasa. Coba hilangkan sisi penutup sambungan
   hanya jika keempat tetangga punya tingkat detail sama.
4. Bandingkan dengan a273c23 pada kamera, waktu, posisi jeep dan resolusi yang sama. Periksa tujuh gambar 1100×442
   (lumpur, jejak dekat, sungai, desa, ngarai, dinding batu, jalur bergerak). Bandingkan setiap piksel, lalu periksa dengan mata.
   Percobaan awal di lumpur mengurangi panggilan gambar tanah 82 ke 37 dan di sungai 172 ke 91. Ini belum angka FPS HP.
   Hasil waktu server awal terganggu tes lain, perlu uji bergantian tanpa beban lain.
5. Jalankan HANDOFF bagian 6 dan node speed.js. Saat membandingkan fisika, jalankan dua exact.js lama saat
   tools/web/index.html masih sama dengan versi lama. Jika index.html lebih baru, pengecekan versi bisa memuat ulang
   halaman _o2 dan menghilangkan window.T. Periksa file keluaran benar-benar baru.

### Hasil sementara setelah pemeriksaan piksel
- BATALKAN penghilangan sisi penutup petak, termasuk bila empat tetangga memakai detail sama. Terlihat garis di perbandingan
  piksel gambar lumpur. Ada 220 piksel berubah lebih dari 2 tingkat warna dan selisih maksimum 22/255. Pertahankan seluruh sisi.
- Pertahankan pengaman sambungan lereng. Cek selisih tinggi antara titik tengah tepi detail tinggi dan interpolasi dua ujung
  detail rendah. Jika >1,75 m dan dua tetangga berbeda detail, nonaktifkan penyaringan oleh bukit untuk frame tersebut.
- Gunakan satu kali gambar per sisi ban (forceSinglePass pada bahan cap dengan MaxEquation dan tanpa uji kedalaman).
  Uji lintasan menyerong yang melintasi kedua tepi peta 32 m. Bandingkan isi ownRT dengan semua salinan aktif, tanpa scissor.
- Bandingkan waktu gambar tanah lama/baru bergantian di satu sesi Chromium. Pisahkan pemanasan dan jangan jalankan tes lain
  bersamaan. Angka server hanya untuk perbandingan. Pakai Speed test HP untuk keputusan akhir.

### Hasil akhir di server untuk calon versi 20261228.2

Tiga perubahan lokal di index.html mengikuti butir 1–3 di atas. Semua penutup sambungan dipertahankan.
Versi game publik masih 20261228.1 selama menunggu persetujuan pemilik. Target 10× belum tercapai.

| Tempat | Panggilan gambar tanah | Segitiga tanah | Waktu median lama → baru (ms) | Penghematan waktu |
|---|---:|---:|---:|---:|
| Lumpur | 82 → 37 | 85.772 → 51.212 | 1.934,2 → 1.475,6 | 23,7% |
| Sungai | 172 → 91 | 154.892 → 92.684 | 2.495,0 → 2.094,1 | 16,1% |
| Ngarai | 41 → 22 | 50.700 → 36.108 | 1.400,9 → 1.089,5 | 22,2% |

Chromium dengan SwiftShader di server, tanpa tes lain. Kamera dan kondisi sama, selang-seling cara lama dan baru
dengan urutan dibalik, pemanasan sekali lalu enam sampel per cara. Ukur gambar tanah dan petak detail saja sampai
readPixels selesai. Waktu di lumpur cukup bervariasi. Biaya memilih petak di CPU dan bagian lain game belum termasuk.
Jangan pakai angka ini untuk memprediksi FPS HP.

- Bandingkan PNG langsung dari kanvas 1100×442 dengan waktu, kamera dan gerak yang sama. Piksel berbeda di lumpur 0,
  jejak dekat 11, sungai 7, desa 7, ngarai 9, tebing 18, jalan 4. Total 56 dari 3.403.400. Maksimum 3/255 per kanal
  di desa. Di tempat lain paling jauh 1/255. Tidak terlihat penurunan detail pada tujuh contoh ini.
- Uji 180 kelompok cetakan termasuk 19 lintasan satu tepi dan 6 lintasan dua tepi. Bandingkan 12 salinan ownRT
  terhadap cara lama yang menggambar semua salinan dua sisi tanpa scissor. Selisih 0 dari 50.331.648 byte.
  Jumlah panggilan gambar cetakan tajam yang dihitung turun dari 1.440 ke 217. Luas total area tulis tinggal 12,44%.
- Hasil tes bagian 6 dan speed.js ada di HANDOFF bagian 3. Jangan mengulang percobaan menghapus penutup petak.

Untuk sesi berikutnya, periksa versi dan git status dulu. Bila index.html masih sama dengan a273c23,
lampiran percakapan Red-Summit-20261228.2.patch memuat ketiga perubahan. Dari akar repo jalankan
`git apply --check Red-Summit-20261228.2.patch` lalu `git apply Red-Summit-20261228.2.patch` jika cocok.
Setelah itu `git hash-object index.html` harus menghasilkan `46838d53678307efb687c681a96c6128ff9cdafd`.
Jika sudah cocok sejak awal, jangan pasang dua kali. Red-Summit-perbandingan.html berisi 14 PNG dan pembanding 2×.
Kedua lampiran ada di ruang kerja percakapan, tidak ikut push dokumentasi.

Tunggu izin pemilik untuk push kode. Sesudah rilis, periksa versi di Pages dan ulang Speed test di HP yang sama
pada 1100×442, Rusty, Sharp, POM 0, tanpa muatan. Bandingkan FPS, 1% low, sendatan dan Prep terhadap bagian 3.
Periksa sambungan tanah saat kamera bergerak di bukit dan jejak saat melintasi batas peta. Jika hasil memburuk,
uji tiga perubahan terpisah. Jika sungai tetap paling lambat, pisahkan biaya tanah di sungai sebelum mengubah air.
