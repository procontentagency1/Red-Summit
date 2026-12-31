# Rencana Red Summit

Mulai dari posisi sekarang dan urutan optimasi selanjutnya. Bagian bertanggal mencatat keputusan pada saat pengujian masing-masing.

## Tujuan
- Di HP, pertahankan 30 FPS stabil dan arahkan mutu visual melampaui PS3. Sediakan setelan lebih tinggi di laptop dan PC.
- Tetap jalan di browser.
- Open world yang saling terhubung, tanpa gerbang dan tanpa layar loading.
- Lebih seru dari sekadar simulasi lumpur: selalu ada alasan untuk jalan lagi.

## Posisi sekarang

**Versi terbaru 20261231.13**, lihat [tepi air](#tepi-air-2026123113).
**Acuan sungai 20261231.3.** [Tahap 5](#lapisan-sungai-202612313)
selesai. [Hasil HP dan usulan berikutnya](#river-test-hp-202612313) mengarahkan
percobaan ke material tanah biasa sambil mempertahankan pantulan.
 [Tahap 4](#warna-dan-normal-202612312)
selesai. [Hasil Android](#river-test-hp-202612312) menunjukkan manfaat
kecil dari melewati campuran warna dasar dan peta normal di kelompok FORD.
[Hasil HP tahap 3](#river-test-hp-202612311) tidak mendukung Slope split.
Eksperimen itu diarsipkan di `e028da8`. Hasil HP 20261230.5 belum tersedia.
[Tahap 2](#kelompok-tanah-luar-202612305)
memisahkan kelompok material luar lewat River test. [Pengukuran tanah luar](#uji-tanah-luar-202612304)
adalah tahap 1 dari rangkaian optimasi baru. Tahap 1 rencana lama selesai. Tanah dan alur di sekitar jeep
sekarang lebih stabil pada uji kamera diam. Lihat [hasil gambar](#kestabilan-tanah-202612302)
dan [prototipe sungai](#prototipe-sungai-202612301). Rincian lama di bawah
menyimpan riwayat eksperimen. Angka dari versi berbeda tidak dapat dipakai
untuk mengklaim kenaikan FPS pada versi terbaru.

- [River test HP 20261230.4](#river-test-hp-202612304) selesai. Prioritas
  tahap 2 adalah tanah luar. Mode polos hanya mengukur potensi.
- [River test HP 20261230.3](#river-test-hp-202612303) sudah diterima.
  Cached patch menang 6/6, median +4,4%. Percobaan ini disimpan dalam
  riwayat git.
- [River test HP 20261230.2](#river-test-hp-202612302) sudah diterima.
  Normal mencapai 25,0 FPS di sungai dan 22,5 FPS saat menyeberang.
  [Prototipe langkah 4](#petak-sungai-202612303) tersedia di River test .3. Acuan Speed test lama 20261229.6 setelah
  restart adalah Mud idle 31,0, River 24,7 dan Crossing 22,9 FPS. Protokol
  tesnya berbeda. Belum ada Speed test biasa untuk .2.
- Pertahankan resolusi, ketajaman, kedalaman alur, kilap lumpur, tepi jejak,
  percikan, fisika dan rasa menyetir. Pemilik menerima penurunan lokal 1–2%
  hanya jika ada peningkatan jauh lebih besar di area lain. Penurunan 4% di
  lumpur tidak diterima. Target praktis 30 FPS stabil, visual melampaui PS3
  dengan suasana alam, air dan lumpur mendekati referensi PS4 milik pemilik.
- Grid cache tetap khusus tes. Cached patch dan Soft bed diarsipkan di .3. Jangan menyimpulkan salah
  satunya menang dari hasil Chromium atau dari perubahan jumlah piksel.

## Urutan optimasi selanjutnya

1. **Ukur satu perangkat lebih dulu.** River test 20261231.3 sudah diukur. Pakai Speed test
   biasa untuk memeriksa dampak di luar sungai saat membandingkan kandidat. Simpan hasil asli beserta nomor versi, resolusi, kendaraan,
   POM, muatan, Ford HD, kondisi baterai dan pemanasan. Usahakan satu sesi awal
   dan satu sesudah 10 menit bermain. Jika tidak ada angka perangkat, lanjutkan
   eksperimen terisolasi yang dapat dibalik tanpa mengaktifkannya di gameplay.
2. **Uji setiap perubahan terpisah.** Bandingkan Normal, optimasi saja, visual saja
   lalu gabungan keduanya di Crossing dan River dalam satu sesi. Perhatikan
   apakah penghematan berubah saat bergerak. Gunakan median selisih berpasangan, jumlah kemenangan, 1% low dan
   sendatan per detik. GPU n/a bisa terjadi di Android. Pakai waktu frame
   aktual jika itu terjadi. Jangan mengurangkan waktu CPU dari total untuk
   menebak waktu GPU. Untuk cache simpul, jalankan Terrain test secara terpisah.
3. **Jika satu kandidat menang konsisten**, siapkan uji A/B berikutnya pada
   jam berkendara normal. Sertakan kedua arah, mundur, ban terangkat, belokan
   tajam, genangan dangkal dan perjalanan lebih dari 32 m agar peta tapak
   bergeser. Periksa POM aktif dan mati, kamera rendah, perbatasan petak,
   tanjakan, objek penarik dan muatan. Gabungan Cached patch + Soft bed memerlukan
   uji tersendiri. Sasaran awal kenaikan median Crossing minimal 10% dengan
   setidaknya 5 kemenangan dari 6 pasangan pada dua sesi. Periksa variasi
   Normal vs Normal sebelum menyebut selisih kecil sebagai kemajuan.
4. **Jika material polos jauh lebih ringan dan dua kandidat lemah**, ambil
   satu area desa 44 × 44 m. Pisahkan warna dasar, kemiringan dan campuran
   material tetap dari cahaya, kilap, arah pandang, jejak ban dan gerak air.
   Coba hilangkan cabang shader yang pasti tidak dipakai di seluruh petak.
   Sebelum membuat peta baru, cek data yang tersedia di maskT, lightT, fordAB
   dan fordC. Sasaran penghematan awal sekitar 4 ms per gambar pada acuan
   22,5 FPS. Bandingkan waktu muat, memori, ketajaman dan sambungan antarpetak.
   Lihat [rincian teknik](#arah-eksperimen-besar-setelah-tes-tanah).
5. **Jika selisih kontrol material kecil**, ukur biaya pengiriman geometri,
   bayangan, objek di balik bukit dan persiapan CPU per langkah. Periksa
   pekerjaan nyata sebelum memilih Web Worker, WebGPU atau merombak mesin.
   Bila ada kedipan tersisa, isolasi perubahan warna dan normal pada garis
   batas kedua grid dengan kamera tetap. Uji perubahan pusat dan gerakan
   kamera secara terpisah. Jangan meratakan relief agar hasil tes terlihat baik.
6. **Sesudah ada ruang performa**, perbaiki aliran di belakang batu, arah
   pecahnya busa, pantulan tepi dan interaksi ban dengan air. Lanjutkan
   variasi siluet daun, warna vegetasi dan bayangan. Ukur tiap perubahan
   terpisah dengan sudut dan pencahayaan setara. Rencana memecah kode dan
   memperluas wilayah tetap ada dalam daftar jangka panjang.

## Tahap jangka panjang
0. SELESAI: alat tes dan skrip pembuat aset ada di `tools/` (lihat tools/README.md).
1. SELESAI. Pengukuran FPS dan fisika di HP (lihat HANDOFF bagian 3). Pemeriksaan pembaruan saat online sudah terpasang. Speed test lebih teliti: nomor versi, diulang bergantian, waktu hitung dipisah, sendatan dihitung, pindah otomatis ke sungai/desa/ngarai, tombol salin.
   - Beban jejak diukur dengan "Without deep tracks". Pertahankan ukuran dan ketajaman petak jejak.
   - Waktu fisika dan persiapan gambar sudah diukur. Belum ada keputusan untuk memindahkan fisika ke Web Worker.
2. Pecah kode jadi file kecil per urusan mengikuti [rencana portabilitas](#persiapan-migrasi-ke-godot-atau-engine-lain). Tampilan dan perilaku harus sama persis, dibuktikan dengan uji.
3. Satu sudut contoh mutu tinggi (pohon, rumput, rumah, batu, jalan, air), dinilai dengan mata dan Speed test. Dipakai sebagai patokan.
   - Foto tekstur untuk rumah, jembatan, pagar, papan (mulai dari desa awal).
   - Pohon dan semak jauh dari foto utuh; aset foto/pindaian yang gratis dan boleh dipakai; warna diseragamkan.
   - Kompresi tekstur.
4. Kotak balok aset dan resep wilayah, dengan jatah berat per daerah dan pemeriksa otomatis (nyangkut, jalan buntu, jatuh tanpa jalan naik).
5. Pemuatan bertahap di sekitar jeep. Rawa jadi percobaan pertama resep dan disambung ke peta utama.
6. Sebarkan mutu sudut contoh ke semua rute (termasuk tampilan sungai yang baru ada di satu titik).
7. Rute menuju puncak diperpanjang: berkelok, curam, bercabang banyak, semua sempit; makin dekat puncak makin menantang.
8. Wilayah baru: gunung salju (licin, badai), pesisir dan bukit pasir (amblas, pasang laut).

## Persiapan migrasi ke Godot atau engine lain

Pemilik menyetujui persiapan bertahap. Browser Android tetap platform utama
dan pengukuran performa sungai tetap prioritas. Keputusan pindah engine
menunggu bukti dari prototipe.

### Saat mengembangkan fitur browser

- Pisahkan aturan kendaraan, medan, lumpur, air dan misi dari cara Three.js
  menggambar, Rapier menghitung kontak, serta browser membaca input dan
  menyimpan progres. Contohnya, logika jejak menerima posisi kontak roda,
  arah dan kadar lumpur. Kode gambar menerjemahkannya menjadi lekukan dan
  tekstur. Hindari membuat salinan data besar setiap frame.
- Simpan parameter kendaraan, rute dan material dalam data berversi yang
  bisa dibaca lintas engine seperti JSON. Catat satuan, sumbu, titik asal,
  langkah waktu, ID aset dan nilai bawaan. Pertahankan aset GLB, tekstur,
  suara, sumber dan lisensinya. Jaga kompatibilitas rs-save. Untuk aplikasi
  native, rancang ekspor dan impor karena penyimpanan browser terpisah.
- Untuk tiap optimasi, dokumentasikan rumus, masukan, keluaran, asumsi,
  biaya terukur, kasus gagal dan cara mengulang pengujian. Tandai bagian
  yang perlu ditulis ulang seperti shader, antarmuka HTML dan integrasi fisika.
- Saat tahap 2 dimulai, pisahkan satu bagian per commit. Awali dengan data
  satu jeep. Bandingkan fisika langkah demi langkah, gambar, performa,
  simpanan lama dan pemuatan offline sesuai HANDOFF bagian 6. Perbarui
  daftar berkas offline serta petunjuk sumber kode saat modul dipisahkan.

### Percobaan Godot native di Android

Buat prototipe terpisah dengan satu jeep, satu area lumpur dan satu sungai.
Rekam input dan lintasan versi browser sebagai acuan. Ulangi start di lumpur,
pengereman, belokan, mundur dan menyeberang. Bandingkan jarak, kecepatan,
respons suspensi, rasa menyetir, alur hingga 20 cm dan interaksi air.
Tetapkan toleransi lintas engine sebelum menguji dan catat penyimpangannya.

Pakai HP, resolusi gambar, kamera, muatan dan detail yang setara. Ulangi
bergantian saat HP dingin dan hangat. Bandingkan FPS median, 1% low,
sendatan, memori, waktu muat dan tangkapan layar. Hitung juga pekerjaan
untuk memindahkan aset, shader, UI, fisika dan progres pemain. Ajukan
migrasi penuh hanya bila keuntungan konsisten dan sepadan dengan biaya,
dengan kualitas visual dan rasa berkendara tetap terjaga.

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
Resolusi, tekstur, pola ban, kedalaman alur, lumpur, fisika dan cara menyetir harus tetap. Langsung push ke main setelah pengujian sesuai instruksi terbaru pemilik.
Pemilik mengizinkan push dokumentasi selama investigasi supaya agen lain bisa melanjutkan.

Rencana awal eksperimen 20261228.2 sebelum pengujian (lihat keputusan akhir di bawah)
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

### Hasil akhir di server untuk versi 20261228.2

Tiga perubahan di index.html mengikuti butir 1–3 di atas. Semua penutup sambungan dipertahankan.
Versi 20261228.2 sudah tayang di GitHub Pages, diverifikasi sesuai commit 1034b42. Target 10× belum tercapai.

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

Tiga commit sudah masuk main. Jangan pasang patch lagi. Urutannya 1a77ff4 (lapisan tanah), 3d1ca4f (jejak),
1034b42 (petak tertutup bukit). Berkas perbandingan di percakapan berisi 14 PNG dan data waktu dalam CSV.

Langkah selanjutnya, ulang Speed test di HP yang sama
pada 1100×442, Rusty, Sharp, POM 0, tanpa muatan. Bandingkan FPS, 1% low, sendatan dan Prep terhadap bagian 3.
Periksa sambungan tanah saat kamera bergerak di bukit dan jejak saat melintasi batas peta. Jika hasil memburuk,
uji tiga perubahan terpisah. Jika sungai tetap paling lambat, pisahkan biaya tanah di sungai sebelum mengubah air.

## Sungai dekat desa awal

**Prioritas pertama adalah menaikkan FPS dan mengurangi sendatan di HP dengan gambar sekarang tetap utuh.**
Setelah terbukti lebih lancar, tingkatkan interaksi air dan tampilan sungai satu per satu. Pemilik merasa versi
20261228.2 jauh lebih lancar secara umum, tetapi FPS masih turun di sungai. Air dan percikan terasa kurang nyata
dibanding lumpur. Pengukuran HP dilanjutkan pada 20261228.3. Rencana visual tetap menunggu kenaikan FPS.

### Apa yang sudah diketahui

Pada 20261228.1 saat jeep diam, sungai 24,2 FPS dan 18 dari 131 gambar terlambat lebih dari 50 ms.
Tanpa permukaan air 26,9 FPS dan 7 dari 146 gambar terlambat. Di kedua tes, 1% low tetap 17,1 FPS.
Di index.html, "Without water" menyembunyikan objek permukaan air. Tanah di bawahnya tetap digambar.
Tes diam juga belum mengukur percikan saat menerobos air. Penyebab utama belum diketahui.

### Urutan mencari penyebab dan memperbaiki performa

1. Catat hasil 20261228.2 di HP dengan pengaturan yang sama seperti bagian 3 HANDOFF. Bandingkan saat
   mendekati sungai, diam di tepi, menyeberang pelan, menyeberang cepat dan keluar ke darat. Ulangi rute
   otomatis dengan kamera tetap, lalu coba arah lain. Balik urutan tes kedua agar panas HP tidak berat sebelah.
2. **Dugaan tanah dan air digambar bertumpuk.** Uji empat kondisi di lokasi yang sama, yaitu normal,
   tanah saja, air saja dan keduanya disembunyikan. Pertahankan objek lain. Bandingkan waktu per gambar.
   Jangan menjumlahkan penghematan tiap tes. Jika tanah mahal, cari hitungan tekstur dasar sungai yang
   hasilnya tertutup sepenuhnya. Pertahankan dasar yang terlihat melalui air dangkal.
3. **Dugaan efek air HD atau pemandangan sekitar mahal.** Pisahkan uji arus, pembacaan tekstur pantulan,
   bebatuan dan vegetasi. Ubah satu hal setiap kali, khusus mode tes. Bedakan biaya membuat peta pantulan
   saat persiapan dari biaya membacanya saat bermain. Jika pantulan mahal, coba pakai ulang hasil hitungan.
4. **Dugaan percikan saling menutupi saat bergerak.** Bandingkan penyeberangan identik dengan dan tanpa
   percikan. Jika terbukti berat, batasi gambar transparan ke bagian yang berisi percikan dan gunakan ulang
   objek tetesan. Jangan kurangi jumlah percikan yang terlihat atau mengubah efek lumpur.
5. Pilih penyebab terbesar yang terukur. Uji satu perubahan per commit. Catat FPS, 1% low, sendatan
   di atas 50 dan 100 ms, fisika per langkah, persiapan dan waktu panggilan gambar di CPU. Saat FPS turun,
   bisa ada lebih banyak langkah fisika per gambar. Periksa biaya per langkah sebelum menarik kesimpulan.

Lanjut ke visual setelah tes HP berulang menunjukkan FPS sungai naik di luar variasi antarputaran, 1% low
dan sendatan tidak memburuk, serta rute lain tetap lancar. Pertahankan resolusi, detail, fisika dan rasa menyetir.
Jalankan HANDOFF bagian 6. Bandingkan gambar dan rekaman pada posisi yang sama, terutama dasar sungai,
tepi air, pantulan dan ban bergerak. Setelah diuji, langsung push ke main dan tunjukkan hasilnya.

### Interaksi air setelah performa membaik

- Saat masuk, mulai riak tepat di titik sentuh tiap ban. Pelan cukup riak kecil. Saat melaju cepat, dorong
  lembaran air ke samping, pecah menjadi tetes besar yang jatuh melengkung dan kabut halus yang cepat hilang.
  Sesuaikan dengan kedalaman, arah roda dan kecepatan relatif terhadap arus. Hindari semburan saat diam.
- Saat menyeberang, buat gelombang V di belakang jeep, melebar dan memudar mengikuti arus. Tetes yang jatuh
  kembali memicu riak kecil. Coba simulasikan hanya daerah sekitar jeep dengan peta riak lokal.
- Saat keluar, hentikan semburan dari roda yang sudah di darat. Sisakan kilau basah pada ban dan bodi bawah
  sesuai tinggi air, lalu tetesan yang makin jarang. Jaga pola lumpur dan jejak ban tetap terbaca.

### Tampilan air setelah performa membaik

- Buat dasar terlihat jelas di bagian dangkal. Tambah warna dan kurangi kejernihan secara bertahap sesuai
  kedalaman. Hindari garis tegas di pertemuan air dan tanah.
- Arahkan riak mengikuti aliran. Coba peta arah arus yang dihitung sekali, lalu gerakkan dua pola riak
  dengan skala berbeda agar pengulangan sulit terlihat. Gunakan riak yang sama untuk membelokkan pantulan.
- Tempatkan busa tipis di sisi batu yang dihantam arus dan pusaran kecil di belakangnya. Biarkan busa
  hanyut dan menghilang. Pertahankan bagian tenang agar perbedaan kekuatan arus terasa.

Bandingkan tiap tambahan dengan versi sungai yang sudah dipercepat. Periksa video gerak normal dan lambat
serta waktu gambar di HP. Jika tambahan menghabiskan kenaikan performa, cari cara lebih ringan sebelum rilis.

### Investigasi awal sungai pada 20261228.2

- photographMirrors membuat peta pantulan sekali saat memuat game. Saat bermain tetap ada biaya membaca peta itu.
- Satu pengambilan gambar di FOREST 664, Chromium 1100×442, POM 0, mencatat 529 panggilan dan 503.055 segitiga
  termasuk bayangan. Tujuh permukaan air dikirim ke proses gambar, termasuk danau dan penyeberangan lain.
  Batu khusus di sungai menyumbang 26.363 segitiga. Angka ini belum menunjukkan berapa piksel yang terlihat
  atau berapa lama GPU HP mengerjakannya.
- Bila pengujian HP menunjukkan air mahal, periksa bagian grid yang kering. Shader sudah membuang piksel
  dengan vD <= 0. Uji melewati segitiga yang ketiga sudutnya berada di sisi kering, dengan batas aman.
  Periksa tepian dangkal saat bergerak. Jangan memotong berdasarkan jarak saja.
- Bila batu mahal, uji pengelompokan batu per bagian sungai agar bagian di luar kamera bisa dilewati.
  Bandingkan biaya tambahan panggilan gambar dengan penghematan segitiga. Pertahankan semua collider.

### Versi 20261228.3 untuk mengukur penyebab di HP

- Speed test diperluas dari 15 ke 21 kondisi saat Ford HD aktif. Rincian di HANDOFF bagian 3.
  Ini alat diagnosis. Tampilan bermain biasa belum dioptimalkan lagi.
- Pemeriksaan gambar terpisah di Chromium 550×221 dengan adegan beku memastikan 7 panggilan air,
  90 tanah, 1 kelompok batu dan 2 kelompok percikan hilang hanya pada mode yang sesuai.
  Basic water mengubah efek air lokal dengan detail tanah tetap aktif. Setelah pemulihan semua hitungan kembali.
  Dibanding gambar awal, 15 nilai kanal berubah maksimum 1/255. Mengulang gambar biasa tanpa mengganti mode
  juga mengubah 12 nilai kanal maksimum 1/255. Perbandingan saat menjalankan ulang simulasi tidak identik.
- Laporan HP perlu dibandingkan dalam ms per gambar (1000 dibagi FPS) pada dua putaran secara terpisah.
  Utamakan selisih yang konsisten di kedua putaran. Jika hasil bercampur, ulang saat HP sudah dingin.
  Crossing mengukur biaya menggambar percikan saat melaju. Simulasi partikel dan kabut tetap aktif.
  Belum ada uji terpisah untuk setiap kecepatan, pantulan, vegetasi dan arah kamera.
- Versi 20261228.3 sudah tayang dari commit 72c52b6. Tidak perlu memasang patch lagi. Hasil HP ada di bawah.

### Diagnosis HP 20261228.3

Rusty, Sharp, 1100×442 tetap, POM 0, Ford HD aktif, tanpa muatan. Urutan putaran kedua dibalik.
Waktu per gambar sekitar 1000/FPS, mencakup seluruh game. Tidak ada gambar >100 ms.

| Kondisi | FPS | Putaran 1 / 2 | ms/gambar | 1% low | >50 ms / total |
|---|---:|---:|---:|---:|---:|
| Sungai diam | 25,1 | 25,0 / 25,1 | 39,84 | 15 | 15/137 |
| Tanpa air | 27,8 | 27,8 / 27,8 | 35,97 | 20 | 8/150 |
| Tanpa tanah | 40,1 | 40,1 / 40,1 | 24,94 | 20 | 4/218 |
| Tanpa keduanya | 46,8 | 46,7 / 46,8 | 21,37 | 22,5 | 1/254 |
| Air sederhana | 25,9 | 25,9 / 25,8 | 38,61 | 20 | 13/141 |
| Tanpa batu khusus | 25,1 | 24,9 / 25,4 | 39,84 | 13,3 | 17/137 |
| Menyeberang | 23,7 | 23,7 / 23,7 | 42,19 | 12 | 24/128 |
| Menyeberang tanpa gambar percikan | 23,9 | 24,5 / 23,3 | 41,84 | 12 | 21/130 |

- Tanah termasuk petak jejak memberi selisih terbesar saat diam, 14,90 ms dengan air dan 14,60 ms tanpa air.
  Selisih air 3,87 ms dengan tanah dan 3,57 ms tanpa tanah. Belum ada bukti kuat biaya tambahan besar
  akibat keduanya bertumpuk. Ini perbandingan waktu total, bukan pengukuran langsung GPU.
- Lumpur diam 31,8 FPS, tanpa tanah 58,2 FPS. Selisih 14,26 ms, hanya 0,64 ms lebih kecil daripada di sungai.
  Sungai tanpa tanah dan air masih 4,19 ms lebih lambat daripada lumpur tanpa tanah. Selidiki objek lain
  dan beban CPU dari sudut kamera itu. Fisika sungai 5,47 ms/langkah, lumpur 5,06. Draw CPU 9,68 vs 8,69 ms.
  Jangan menjumlahkan waktu CPU dan GPU atau menganggap seluruh selisih berasal dari dasar sungai HD.
- Percikan menghasilkan 4.512 vs 4.699 partikel, 12,8 vs 13,2 m/putaran, 124 vs 128 cetakan ban.
  Perubahan FPS berbalik arah antarputaran. Biaya menggambar percikan belum terbukti dominan.
  Tes tidak memisahkan biaya membuat dan menggerakkan partikel.
- Target rata-rata 30 FPS perlu menghemat sekitar 6,51 ms saat diam dan 8,86 ms saat menyeberang.
  Uji lokal dulu dengan kamera dan gerak yang sama. Pisahkan tanah dasar, petak jejak dan detail khusus
  penyeberangan tanpa mengubah collider. Periksa juga vegetasi dan objek desa dari arah sungai.
  Bandingkan gambar, fisika, FPS, 1% low dan sendatan sebelum memilih perubahan untuk rilis.

### Tiga referensi visual PS4 dari pemilik

Usulan setelah optimasi sungai. Tiga gambar diam menunjukkan bentuk dan pencahayaan. Gerakan, teknik asli
dan biaya di Android belum bisa diketahui dari gambar. Skala 1–10 di bawah adalah perkiraan kesulitan
untuk tampilan dari kamera bermain di HP, dengan resolusi dan fisika tetap. Gambar pribadi tidak masuk repo.

1. Rawa dan alur ban (8/10). Punggung lumpur di samping alur menangkap cahaya, sementara cekungannya gelap
   dan terisi air. Rawa saat ini membaca trackRT_ untuk warna dan tidak memakai jejak tajam ownT.
   Coba bentuk tonjolan tak beraturan hanya dekat roda memakai riwayat lintasan. Pertahankan jejak lama
   saat kamera berbalik. Uji saat dua alur bersilangan dan saat jeep mundur. Hindari perubahan tabrakan.
2. Jalan yang tenggelam (5/10 untuk cahaya dan warna, 7/10 untuk sambungan alur). Mulai dari sini di satu
   penyeberangan. Pertahankan garis alur melewati tepian. Biarkan dasar memudar mengikuti kedalaman dan
   kekeruhan. Cocokkan kilau tepian dengan arah cahaya pada riak. Pakai ulang peta pantulan dan data kedalaman.
   Periksa dari arah matahari dan arah sebaliknya. Batu, rumput dan ranting jadi penanda kedalaman di tepi.
3. Kendaraan di air dalam (8/10). Bagian gelap di depan bisa berupa lumpur yang sudah menonjol.
   Jangan menyimpulkan semua tonjolan adalah gelombang. Bedakan alur tanah yang tetap di tempat, air yang
   terdorong bodi, dan busa yang tertinggal. Red Summit sudah punya dua lembar air depan dan dua belakang
   di wash, serta riak dan busa di waterFS. Saat ini daya wash bersama terutama mengikuti kecepatan ketika
   ada roda basah. Coba respons tiap sisi sesuai tinggi air dekat roda dan arah gerak. Di tepi miring,
   sisi kering harus tetap tenang. Saat berhenti, biarkan busa memudar di belakang. Coba peta riak lokal
   hanya jika bentuk yang ada belum cukup. Gunakan kedalaman yang ada, jangan ubah rute atau fisika.

Uji pertama setelah ada ruang performa adalah rekaman satu lintasan dari tanah kering sampai keluar air,
pelan lalu cepat, dari belakang dan samping. Cek apakah garis air mengikuti bodi dan busa lepas dari jeep.
Catat FPS, 1% low dan sendatan di HP untuk tiap perubahan. Pertahankan detail lumpur yang disukai pemilik.

### Rilis 20261228.4 dan warna air

Game publik sudah 20261228.4. Pemilik setuju urutan performa, air, lalu evaluasi sebelum atmosfer.
Atas persetujuan pemilik, rilis mencakup geometri (33c9151) dan visual air (6420454).

- Di sheet(), setiap sudut punya kedalaman permukaan air terhadap tanah. Shader mengabaikan bagian dengan
  vD <= 0. Saat membuat indeks sekali, lewati segitiga jika ketiga sudutnya lebih dari 1 cm di sisi kering.
  Jangan ganti tes ini dengan tinggi pusat segitiga. Pertahankan segitiga tepi, urutan gambar dan seluruh posisi.
  Jika kelak ada ombak yang mengubah kedalaman di vertex shader atau muka air naik, periksa ulang batasnya.
- Diperiksa dengan menyusun ulang daftar asli dalam halaman uji lalu mencocokkan urutannya. Semua segitiga
  yang dilewati di tujuh permukaan memenuhi batas. Jumlah segitiga air 14.160 → 8.618 (turun 39,1%).
  Di FOREST 664 jumlah segitiga seluruh adegan 503.055 → 497.513 (turun 1,1%). Tidak ada pengukuran
  peningkatan FPS Android. Bagian kering sebelumnya juga dibuang saat menggambar piksel.
- Chromium 1100×442, POM 0, dari kamera dan waktu sama. Ganti hanya indeks di halaman uji. Jumlah piksel
  berubah di FOREST 655, 664, 667 dan 64 masing-masing 1, 4, 15 dan 1. Maksimum 2/255 per kanal.
  Pada 667 pengadukan air disetel sama secara manual untuk perbandingan. Ini bukan rekaman gerak.
- Eksperimen lain memindahkan urutan gambar petak detail setelah objek padat dan sebelum tanah utama.
  Ada selisih sampai 4/255 pada lumpur. Manfaat waktu belum terukur, jangan sertakan di kandidat ini.
- Contoh warna di halaman uji terpisah menggunakan shader khusus penyeberangan. Kurangi kemiringan riak
  arus dari 0,27 ke 0,18, pantulan lebih netral, kilau lebih lebar dan air dalam lebih keruh kecokelatan.
  Tidak ada perubahan percikan atau simulasi gelombang. Perhatikan apakah pantulan terlalu terang di tengah
  dan apakah batu di bawah air tetap terbaca. Ukur ulang di Android untuk menilai hasil gabungan.
- Lampiran percakapan Red-Summit-air.html memuat pembanding. Red-Summit-20261228.4.patch hanya berisi
  optimasi dan nomor versi, hasil git hash-object index.html 7d74c56d8e11c496906c2593ec70ae0c3332c5fa.
  Red-Summit-konsep-air.patch berisi perubahan warna. Kedua patch sudah diterapkan.
- Fokus optimasi berikutnya tetap waktu gambar tanah. Ukur petak jejak dan detail dasar sungai terpisah
  sebelum menganggap pengurangan geometri air ini cukup untuk mencapai 30 FPS.

## Optimasi lanjutan tanah 20261228.5

Commit 5f3c0cc dibandingkan dengan ee83059. Kamera utama memeriksa batas petak 40 m lalu empat bagian
20 m. Bagian yang masih mungkin terlihat mempertahankan seluruh petak. Batas mencakup penutup tepi 1,8 m,
penurunan tanah 0,8 m dan cadangan 5 cm. Pemeriksaan bukit tetap memakai syarat keamanan lama.
Tidak mengubah geometri, shader, resolusi, jarak detail, air, jejak atau simulasi. Kamera cermin tetap memakai jalur lama.

Pengukuran Chromium di server, kamera dan keadaan permainan sama. Panggilan dan segitiga hanya untuk tanah
termasuk petak halus di sekitar mobil. Pembanding percakapan Red-Summit-tanah-5.html memuat gambar asli.

| Lokasi | Panggilan lama → baru | Segitiga lama → baru | Piksel berbeda dari 486.200 |
| --- | --- | --- | --- |
| Sungai | 90 → 78 | 92.672 → 83.456 | 5 |
| Tepi | 92 → 82 | 94.208 → 84.736 | 5 |
| Tengah | 87 → 75 | 90.368 → 81.152 | 13 |
| Lumpur | 36 → 35 | 51.200 → 50.432 | 2 |
| Ngarai | 21 → 18 | 36.096 → 32.000 | 6 |
| Alur ban | 74 → 74 | 76.800 → 76.800 | 3 |
| Desa | 95 → 88 | 101.888 → 94.720 | 2 |
| Jalur | 37 → 35 | 50.176 → 46.848 | 0 |
| Tebing | 39 → 35 | 53.504 → 50.432 | 24 |

- Total 60 dari 4.375.800 piksel berbeda, maksimum 2/255 per kanal. Uji tambahan menandai petak
  yang dilewati dengan warna merah pada peta kedalaman tanah 288×128. Tidak ada piksel merah pada
  48 lokasi × 4 arah, termasuk 104 sudut dengan pemeriksaan bukit aktif. Sebanyak 1.081 dari 8.152
  panggilan dilewati. Uji ini belum mencakup semua kemungkinan posisi kamera.
- Biaya CPU fungsi cull pada 30 kamera, rata-rata median 8 putaran × 80 panggilan setelah pemanasan,
  urutan dibalik bergantian, naik dari 0,074 ke 0,095 ms. Pada kamera sungai dari 0,096 ke 0,176 ms.
- Waktu pemeriksaan dan gambar lapisan tanah 1100×442 di SwiftShader, tanpa pembaruan bayangan,
  memakai readPixels agar gambar selesai. Median 6 sampel per versi bergantian setelah pemanasan.
  Sungai 2.454 → 2.307 ms (turun 6,0%), tengah 2.798 → 2.692 ms (3,8%), lumpur 1.895 → 1.737 ms
  (8,4%), ngarai 1.819 → 1.476 ms (18,9%). Waktu di server berfluktuasi, terutama untuk lumpur
  yang hanya melewati satu petak. Jangan mengubah angka ini menjadi perkiraan FPS HP.
- Berikutnya ukur Android dengan Rusty, Sharp, POM 0, tanpa kargo, Ford HD aktif, 1100×442 tetap.
  Bandingkan River dan Crossing, termasuk 1% low dan sendatan, dengan 25,1 dan 23,7 FPS pada .3.
  Selisih mencakup perubahan air .4. Untuk mengisolasi optimasi ini perlu tes .4 dan .5 pada HP yang sama.
  Jika masih berat, ukur terpisah kerja shader dasar sungai dan petak halus di sekitar ban.

## Evaluasi air setelah rilis tanah

Hasil HP memastikan versi 20261228.5. Rusty, Sharp, POM 0, tanpa kargo, Ford HD aktif, 1100×494 tetap.
Dua putaran dengan urutan terbalik. Resolusi tes sebelumnya 1100×442 pada .3. Tes baru menggambar
11,8% lebih banyak piksel dan cakupan kamera bisa berbeda. Perbandingan lintas versi tidak mengisolasi
optimasi tanah .5 atau perubahan air .4. Gunakan perbandingan dalam tes yang sama.

| Skenario | FPS | 1% low | Sendatan >50 / >100 ms |
| --- | ---: | ---: | ---: |
| Lumpur diam | 30,2 | 20 | 1 / 0 |
| Berkendara | 31,2 | 15 | 4 / 0 |
| Mulai di lumpur | 29,0 | 15 | 10 / 0 |
| Sungai diam | 23,0 | 15 | 22 / 0 |
| Tanpa air | 25,6 | 15 | 18 / 0 |
| Tanpa tanah | 39,8 | 20 | 1 / 0 |
| Tanpa keduanya | 45,7 | 22,5 | 0 / 0 |
| Air sederhana | 23,7 | 15 | 19 / 0 |
| Tanpa batu penyeberangan | 22,8 | 10,9 | 21 / 0 |
| Menyeberang | 21,8 | 12 | 29 / 0 |
| Menyeberang tanpa gambar percikan | 22,1 | 10 | 27 / 1 |
| Desa | 29,7 | 20 | 1 / 0 |
| Ngarai | 30,4 | 20 | 0 / 0 |

- Sungai diam 23,0 FPS di kedua putaran. Waktu rata-rata per gambar sekitar 43,5 ms, tanpa tanah
  25,1 ms dan tanpa air 39,1 ms. Selisih ini menggambarkan dampak pada keseluruhan gambar.
  Tanah yang disembunyikan mencakup seluruh medan. Belum diketahui berapa bagian dari dasar sungai saja.
- Menyeberang 21,8 FPS di kedua putaran, 29 dari 120 gambar melampaui 50 ms. Fisika 5,42 ms per langkah,
  14,18 ms per gambar, persiapan 1,26 ms dan panggilan render 9,79 ms di CPU. Angka terakhir belum
  mencakup seluruh waktu GPU. Tanpa gambar percikan 22,9 dan 21,3 FPS, masih membuat 4.110 partikel
  dibanding 4.138 saat normal. Data belum mendukung pemotongan percikan, batu atau kualitas air.
- Berikutnya ukur penyeberangan tanpa tanah dan tanpa air secara terpisah pada rute dan resolusi yang sama.
  Pisahkan beban petak halus di dekat ban dan shader tanah sekitar sungai. Pertahankan fisika dan kualitas.
- Pemilik masih melihat riak kasar. Setelah diagnosis, uji riak arus lebih lebar dan lembut serta kilau
  lebih tenang. Bandingkan dari kamera yang sama saat diam dan bergerak, termasuk video untuk menilai
  kedipan. Uji gelombang kendaraan terpisah. Tampilan air .6 tetap seperti .5.

## Air versi 20261228.7 dan 20261228.8

Keluhan utama pemilik adalah riak terlalu kasar, simetris, keluar bersamaan dan bentuk berulang.
Di .7 air tenang memantulkan bentuk lebih luas dengan kilau lebih lembut. Perubahan fase aliran berbeda
menurut lokasi. Arus di sekitar enam batu dan bagian berbusa dihitung saat memuat peta, disimpan
di tekstur 256×256. Gelombang tetap bergerak. Tidak perlu menghitung keenam batu lagi di setiap piksel.
Pantulan jauh dilewati di bagian yang sudah memakai pantulan lokal sepenuhnya.

- Setiap roda punya titik gangguan di dunia, jeda percikan, umur riak dan kekuatan sesuai kedalaman,
  kecepatan dan posisi. Saat mundur, pemetaan depan dan belakang mengikuti arah gerak.
  Perbaikan arah lemparan menyamping mengikuti tanda posisi roda. Ledakan lama 110 tetes dan
  14 gumpalan serentak dari satu titik di depan mobil sudah dilepas. Empat bidang buih memakai
  bentuk, gerak dan koordinat tekstur berbeda. Ini pendekatan visual. Belum ada simulasi fluida.
- Di .8 lokasi penyeberangan desa memakai peta ketinggian air dan jarak tepi 96×96 di tahap vertex.
  Tidak menambah jumlah tekstur pada tahap fragment yang sudah memakai 16. Pada kedalaman sekitar
  23–42 cm bahan dasar berangsur beralih ke pasir dan batu dengan pencahayaan lokal. Bagian terendam
  yang lebih dalam melewati perhitungan lumut, genangan, detail tanah kering dan pantulan langit kedua.
  Pertahankan detail lengkap di tepi air dan dekat jejak baru. Kedalaman bahan ini perkiraan visual
  dari riverAt dan tinggi permukaan tanah. Jangan gunakan untuk fisika.
- Percobaan awal pasir terlalu berbintik. Versi akhir meredam kontras pasir, mempertahankan batu,
  memperhalus peralihan cahaya dan menyamarkan garis batas bawah lembar percikan.
- Speed test sekarang juga mengukur Crossing tanpa tanah dan tanpa air, dengan input dan fisika sama.
  Kedua mode hanya menyembunyikan gambar yang dipilih. Tanpa air masih ada percikan. Bandingkan jarak,
  sendatan, FPS dan 1% low dengan mode normal. Durasi tes bertambah sekitar 14 detik.
- Chromium SwiftShader 1100×494, POM 0. Uji permukaan air terpisah membandingkan shader .6 dan baru
  dengan kamera dan waktu tetap. Median enam sampel setelah pemanasan, urutan lama dan baru bergantian,
  sinkronisasi readPixels. Waktu turun 18,5% di tepi (655), 25,3% di sungai (664), 24,5% di tengah (667).
  Tes 667 memakai stir simulasi. Uji ini tidak mengukur beban semua partikel dan gerakan roda.
- Uji terpisah berikutnya menggabungkan lapisan tanah dan air .6 vs .8, tanpa objek lain atau pembaruan
  bayangan. Waktu ukur mencakup render dan readPixels. Kamera diam, pemanasan lalu enam sampel per versi,
  urutan dibalik bergantian, tanpa proses uji lain. Angka SwiftShader hanya untuk perbandingan relatif.
  - FOREST 664 dari 2508,4 menjadi 2217,5 ms, turun 11,6%.
  - FOREST 667 dari 2545,0 menjadi 2169,2 ms, turun 14,8%.
  - FOREST 655 dari 2322,0 menjadi 2350,1 ms, naik 1,2% (hasil tepi belum menunjukkan penghematan).
- Tes browser simulasi 30 FPS, empat mode Crossing menempuh 13,3–13,4 m per putaran dan tetap
  menghasilkan percikan, termasuk saat disembunyikan. Hasilnya tidak mengukur FPS di Android.
- Lampiran percakapan Red-Summit-air-baru.html berisi tiga pasangan gambar permukaan air dan
  sepuluh cuplikan simulasi penyeberangan berselang 1/6 detik. Pemutaran cuplikan bukan ukuran FPS.
- Acuan Android 1100×494 versi .5, Rusty, Sharp, POM 0, tanpa kargo, Ford HD aktif.
  Uji ulang pada HP dengan pengaturan sama. Perhatikan saat roda masuk satu sisi dahulu, berhenti,
  mundur, keluar ke darat dan melintasi jejak lama. Periksa sambungan pasir, bayangan jeep,
  kontras refleksi langit serta kemunculan serentak percikan saat FPS rendah.

### Acuan kelancaran HP versi .5

Gunakan tujuh skenario normal pada 1100×494 dengan bobot sama. FPS rata-rata 27,9, tiga skenario
mencapai 30 FPS. Dengan 30 FPS sebagai target, bagi FPS tiap skenario dengan 30, batasi maksimal 1
agar kelebihan di satu lokasi tidak menutup kekurangan lokasi lain, lalu ambil rata-rata dan kalikan
100. Hasil 92,1/100 untuk FPS rata-rata dan 55,7/100 untuk 1% low. Ini ukuran pencapaian target,
bukan efisiensi perangkat keras. Saat menyeberang ada 29 dari 120 frame di atas 50 ms (24,2%).
Waktu per gambar perlu turun dari 45,9 ke 33,3 ms untuk mencapai 30 FPS rata-rata.
Jangan mengklaim rasio efisiensi terhadap game PS3 tanpa pengukuran sebanding.

## Rencana vegetasi setelah air

Pemilik menanyakan peningkatan rumput dan pohon. Belum ada perubahan vegetasi di rilis air.

1. Jadikan tepian sungai desa area uji. Simpan kamera dan pencahayaan acuan di tepi, tengah dan jalan
   masuk hutan. Jangan menggeser pohon padat, mengubah jalur atau memakai urutan angka acak bersama
   yang bisa menggeser benda lain. Gunakan benih lokal untuk variasi visual.
2. Rumput dekat memakai kelompok dengan rumpun kurang beraturan, batang membengkok berbeda,
   pangkal teduh dan ujung tembus cahaya. Sisakan tanah di sela rumpun. Tempatkan gelagah di batas
   basah, pakis di bawah tajuk dan rumput kering di area terbuka. Uji rebah setempat dari peta jejak
   di tahap vertex dengan pangkal tetap menempel tanah. Periksa biaya pada GPU HP.
3. Sekarang ada dua bentuk pinus dan satu pohon berdaun lebar di KINDS. Uji tambahan siluet
   dengan puncak asimetris, cabang mati bagian bawah, celah daun dan kulit batang yang lebih kaya
   di dekat kamera. Pertahankan pengelompokan instance dan perbarui gambar jarak jauh dari pohon
   yang sama. Periksa apakah tajuk meloncat saat melewati batas jarak.
4. Angin sudah memakai posisi dunia. Satukan arah hembusan dari rumput ke tajuk, dengan jeda dan
   kelenturan menurut jenis, tinggi dan berat dahan. Hindari goyangan berulang seperti barisan.
5. Potong area transparan kosong pada bidang daun dan kurangi tumpang tindih sebelum menambah rumpun.
   Uji saat kamera menyusuri semak lebat dari dekat, saat menengadah dan melihat hutan dari seberang.
   Di tes .5 lumpur diam 30,2 FPS, tanpa rumput 30,5 dan tanpa pohon 31,4. Angka ini khusus lokasi itu.
   Bandingkan waktu gambar, 1% low, sendatan dan tangkapan layar pada resolusi yang sama.

## Uji vegetasi, jembatan dan penanda • 29 Desember 2026
Di kamera hutan 655 m (tepi sungai, 1100 × 494), dari .8 ke 20261229.2 perintah gambar
vegetasi turun 329 → 36. Pengukuran terpisah dengan SwiftShader kadang lebih lambat saat
tajuk lebih penuh. Lakukan uji di Android sebelum menambah kerapatan. Cek area transparan
yang saling menimpa di tajuk dan rumput. Jika mahal, sesuaikan bentuk bidang dengan siluet
daun lalu bandingkan foto diam dan pergerakan kamera di batas dekat/jauh 72 m.
Di .4 cek keterbacaan panah dari arah datang dan jarak patok ke sisi jalan saat membawa
muatan. Pertahankan winch dan tabrakan jembatan. Jangan kembalikan tabrakan pada penanda.

Hasil akhir 20261228.8 → 20261229.4. Semua perintah gambar pada kamera 64 m turun 417 → 143,
655 m turun 519 → 221 dan 664 m turun 496 → 210. Di dua titik sungai, median tiga render
setelah satu pemanasan (cull, render dan readPixels, Chromium SwiftShader tanpa tes lain,
1100 × 494) justru 4740 → 4997 ms dan 4597 → 4791 ms. Sampel kecil, rentang bertumpang tindih.
Jangan pakai waktu ini untuk menebak FPS Android. Tes 64 m versi lama tumpang tindih dengan
tes lain sehingga waktunya tidak dipakai. Selanjutnya ukur di HP dengan setelan yang sama.
## Pemilahan tanah 20261229.5

Versi sebelumnya mempertahankan seluruh petak 40 m jika setidaknya satu dari empat bagian
20 m terlihat. Sekarang setiap bagian menyumbang satu bit. Pilih satu dari 15 daftar indeks
per tingkat detail untuk bagian yang masih terlihat. Semua petak berbagi daftar yang sama.
Syaratnya grid dan urutan penutup tepi harus identik, jumlah vertex harus muat dalam Uint16
dan langkah grid harus membagi PER/2. Kamera pantulan tetap memakai indeks penuh.
Tidak mengurangi detail permukaan yang terlihat. Jumlah panggilan tanah tetap 520 untuk
sembilan kamera digabung. Segitiga tanah 600.576 → 472.640. Ini hanya bagian tanah.

| Kamera | Segitiga lama | Baru | Piksel beda | Selisih kanal maksimum /255 |
|---|---:|---:|---:|---:|
| Sungai | 83456 | 62976 | 38 | 2 |
| Tepi | 84736 | 64256 | 12 | 1 |
| Tengah | 81152 | 61184 | 32 | 4 |
| Lumpur | 50432 | 37440 | 2 | 1 |
| Ngarai | 32000 | 25600 | 9 | 1 |
| Alur ban | 76800 | 69888 | 6 | 3 |
| Desa | 94720 | 71552 | 14 | 1 |
| Jalur | 46848 | 36736 | 0 | 0 |
| Tebing | 50432 | 43008 | 12 | 1 |

Chromium 1100 × 442. Dua render dalam adegan yang sama, hanya indeks dan pemilahan berbeda.
Uji tambahan 192 kamera pada 288 × 128 membandingkan piksel tertutup tanah dengan latar
kosong. Tidak ada perbedaan siluet. Tes ini tidak memeriksa warna atau kedalaman setiap piksel.

SwiftShader, uji terpisah. Median waktu cull dari 15 kamera pada dua pengulangan
0,41 → 0,49 ms dan 0,48 → 0,63 ms. Lapisan tanah dengan readPixels, satu pemanasan lalu
empat sampel per versi bergantian, median di sungai 2443,5 → 2301 ms, tepi 2744,5 → 2554 ms,
lumpur 1709,5 → 1590,5 ms. Rentang tumpang tindih. Lapisan uji juga memuat objek kamera
bawaan di layer 7. Angka ini hanya pembanding perangkat lunak, bukan FPS game atau HP.
Uji berikutnya di Android sebaiknya memakai perangkat, resolusi dan kualitas tetap. Cek
River, Crossing, Driving dan 1% low. Jika CPU meningkat, bandingkan biaya ridgeHides per bagian.
## Perhitungan tanah dan bayangan • 20261229.6

Data HP pemilik versi 20261229.5, 1100 × 494 fixed, rusty, sharp, POM 0, tanpa muatan.
Jangan gunakan angka .5 tanggal 28 sebagai hasil tanggal 29. Keduanya punya resolusi sama.

| Skenario | FPS | 1% low | Sendatan >50 ms | Fisika ms/langkah | Draw ms/frame |
|---|---:|---:|---:|---:|---:|
| Mud idle | 30,4 | 20,0 | 1 | 5,79 | 5,02 |
| Driving | 30,9 | 15,0 | 5 | 5,74 | 4,79 |
| Mud launch | 29,1 | 15,0 | 9 | 5,81 | 4,89 |
| River | 23,8 | 10,9 | 18 | 5,94 | 6,44 |
| Crossing | 21,5 | 10,9 | 28 | 5,78 | 6,72 |
| Village | 28,2 | 20,0 | 2 | 5,19 | 6,11 |
| Canyon | 29,8 | 17,1 | 2 | 5,91 | 4,54 |

Tanpa tanah, River 40,3 dan Crossing 35,4 FPS. Tanpa air masing-masing 26,7 dan 23,0.
Tanpa gambar percikan, Crossing 21,2. Draw mengukur panggilan CPU. Waktu GPU tidak tersedia.

- levelPatch memeriksa seluruh sampel sumber untuk petak detail 10 × 10 m. Bila panjang
  komponen horizontal normal kurang dari 0,36 di semua titik, interpolasi di dalam segitiga
  juga memenuhi batas ini. Tinggi komponen vertikal minimal 0,93295 melampaui ambang 0,93.
  LEVEL_PATCH menghapus bagian tebing dari shader. Pertahankan versi lengkap di lereng dan
  luar batas. Periksa kembali syarat bila rumus normal, ukuran petak atau ambang tebing berubah.
- Bayangan dekat badan muat dalam radius 3 m. uShadeRadius melebar bila posisi kontak ban
  ditambah margin 0,73 m memerlukannya. Jangan ganti dengan jarak tetap untuk semua kendaraan.
- Sampel sumbu jalur hutan tiap 0,5 m mencakup 2.935 posisi. 1.500 lolos. Di 6.337.500
  vertex yang lolos tidak ada komponen vertikal di bawah 0,93. Uji ini terpisah dari
  perjalanan jeep karena pusat petak saat mengemudi ikut bergeser menurut arah jeep.
- Chromium 1100 × 442. Bandingkan Full patch shader dan As it is pada adegan dan waktu yang sama.
  Total 128 piksel berbeda dari 4.375.800. Perbedaan tertinggi 5/255 per kanal warna.
  Shader ringan aktif pada sungai, tepi dan tengah penyeberangan, lumpur, desa dan ngarai.
  Alur, jalur dan tebing mempertahankan perhitungan tebing. Jumlah segitiga dan panggilan sama.

Versi percobaan yang membatasi bayangan pada setiap petak sempat menambah waktu render
di River sekitar 8%. Versi akhir hanya membatasi perhitungan bayangan ketika LEVEL_PATCH aktif.
Uji petak dekat saja memberi median lebih rendah di empat titik. Hasil seluruh lapisan tanah
lebih beragam. Waktu render di bawah dalam ms pada Chromium SwiftShader 1100 × 494, kamera
diam, layer uji tanah termasuk readPixels, satu pemanasan lalu enam sampel tiap varian bergantian.

| Lokasi | Full patch shader | As it is | Perubahan waktu |
|---|---:|---:|---:|
| river | 2281.5 | 2210.0 | -3.1% |
| bank | 2617.5 | 2386.0 | -8.8% |
| mud | 1666.5 | 1733.0 | +4.0% |
| cross | 2167.0 | 2220.5 | +2.5% |

Rentang sampel bertumpang tindih. Ini tidak mengukur FPS game Android. Cross adalah foto
di tengah sungai, bukan simulasi bergerak. Bandingkan As it is dengan Full patch shader
di Mud idle, River dan Crossing pada HP dalam satu laporan. Pembanding memaksa shader lama
sepanjang rute. Saat melintasi lereng, keduanya bisa memakai shader lama. Tes bertambah
enam putaran pendek. Jika berulang kali lebih lambat atau 1% low memburuk, evaluasi kembali
pemilihan shader. Periksa juga biaya kompilasi awal dua varian pada perangkat Android.

## Uji berulang tanah 20261229.7

Data HP 20261229.6 dari pemilik, 1100 × 494 fixed, rusty, sharp, POM 0, tanpa muatan.
HP baru di-restart. Utamakan pasangan dalam sesi yang sama. Perbandingan lintas tanggal
dapat terpengaruh suhu, proses latar, baterai dan urutan pengujian.

| Lokasi | Full patch shader | As it is | Selisih FPS | Sendatan >50 ms lama → kini |
|---|---:|---:|---:|---:|
| Mud idle | 29,6 | 31,0 | +4,7% | 0 → 0 |
| River | 24,1 | 24,7 | +2,5% | 13 → 12 |
| Crossing | 22,4 | 22,9 | +2,2% | 28 → 17 |

Dua putaran di atas memberi petunjuk awal. Crossing tanpa tanah mencapai 38,6 FPS dan
tanpa air 25,0 FPS. Jangan menganggap efek menghilangkan tanah sama dengan potensi cache.

Terrain test di menu saat menyetir terpisah dari Speed test. Ketiga mode di tiap lokasi
berurutan dalam satu putaran. Ulang enam putaran dengan semua permutasi ABC, CBA, BCA,
ACB, CAB, BAC. Lokasi pertama juga bergiliran. Tiap mode mendapat satu frame awal dan
pemanasan 850 ms sebelum sampel sekitar 2,7 detik. Total 54 sesi pendek.
- A Full patch shader menguji petak sekitar jeep tanpa optimasi khusus lahan datar.
- B As it is memakai jalur normal 20261229.6.
- C Grid cache memakai B dan menyimpan dua sampel warna dasar serta dua suku tetap
  fase awan pada simpul grid tanah. Tekstur RGBA32UI 673 × 353 berukuran sekitar 3,6 MiB.
  Dibuat sekali dalam tes, dilepas pada akhir atau pembatalan. Shader membaca empat nilai
  dari satu texel. Posisi simpul tepi dan kedua tingkat detail harus sama dengan grid asli.
  Pencahayaan bergerak, jejak, permukaan air dan petak detail dekat jeep tetap dinamis.

B vs A mengukur efek shader .6, C vs B mengukur cache. Ringkasan memakai median enam
perubahan relatif FPS per pasangan pada putaran yang sama dan jumlah kemenangan sebelum
pembulatan. FPS gabungan dan enam angka per putaran tetap ada. Bandingkan juga 1% low,
sendatan, jarak tiap lintasan dan perubahan dari putaran awal ke akhir. Restart tidak
dikontrol langsung. Urutan seimbang membantu mengurangi bias pemanasan. Jangan menganggap
selisih kecil atau hitungan kemenangan sebagai bukti statistik. Target 10–20% belum terbukti.
Pemilik menerima penurunan 1–2% hanya bila keuntungan di tempat lain jauh lebih besar.

Sembilan pasang gambar B dan C pada Chromium 1100 × 442. Sebanyak 161 piksel berbeda dari
4.375.800 dan maksimum 10/255 per kanal. Panggilan gambar dan segitiga sama. Perbandingan
tersedia di lampiran Red-Summit-tanah-11.html. Gunakan node speed.js terrain setelah setup
_t2 untuk menguji urutan, hitungan median dengan jam simulasi, pembatalan, cache dan save.

Waktu lapisan tanah dalam ms pada Chromium SwiftShader 1100 × 494 dengan readPixels.
Median setelah mengeluarkan sampel pertama tiap mode, enam sampel bergantian per mode.
Cross adalah kamera diam di tengah air, sedangkan Crossing di HP bergerak.

| Kamera | B | C | Perubahan waktu |
|---|---:|---:|---:|
| river | 2030.0 | 1985.5 | -2.2% |
| bank | 2243.5 | 2188.5 | -2.5% |
| mud | 1375.0 | 1376.5 | +0.1% |
| cross | 1865.5 | 1880.0 | +0.8% |

Rentang tumpang tindih. Manfaat belum terbukti. Pertahankan C khusus di tes sambil
menunggu data GPU HP. Hindari menambah biaya memori ke permainan utama tanpa bukti.

## Arah eksperimen besar setelah tes tanah

1. Profil di HP. Coba EXT_disjoint_timer_query_webgl2 bila tersedia. Baca secara asinkron,
   abaikan sampel disjoint. Hindari readPixels saat bermain. Jika tidak tersedia, jalankan
   pengukuran bergantian memakai geometri dan depth sama, material sederhana dibanding asli.
   Pisahkan biaya tekstur, bayangan, tanah, dan transparansi air. Gunakan rute dan kamera
   rekaman tetap untuk membandingkan beban render, lalu validasi dengan simulasi normal.
2. Prototipe area penyeberangan desa dahulu. Buat data material per petak sebelum game
   berjalan untuk warna dasar, bobot campuran material dan kondisi basah statis. Simpan
   detail frekuensi tinggi, normal, pencahayaan bergerak, sudut kamera, alur ban dan
   pantulan sebagai lapisan dinamis. Periksa memori puncak, waktu muat, batas petak,
   tekstur berulang, perubahan sudut pandang dan goyangan detail saat kamera bergerak.
   Data penyeberangan fordAB dan fordC sudah ada. Ukur berapa banyak kerja material lama
   yang masih terjadi sebelum ditimpa lapisan akhir. Jangan sekadar menambah sampler
   karena shader penyeberangan sudah memakai 16 sampler fragmen.
3. Untuk air, fordCurrent sudah mengarahkan arus di sekitar batu. Coba simulasi offline
   berdasarkan relief sungai untuk peta kecepatan, pusaran dan busa di belakang rintangan.
   Pertahankan reaksi jeep secara langsung. Rujukan teknis Carlos Gonzalez-Ochoa,
   Rendering Rapids in Uncharted 4, SIGGRAPH 2016, https://advances.realtimerendering.com/s2016/
   Gagasan material tanah di atas adalah usulan untuk Red Summit.
4. Sebelum merombak mesin, uji satu area dengan resolusi sama. Pada 22,9 FPS anggaran
   penyeberangan sekitar 43,7 ms per frame. Untuk mencapai 30 FPS perlu menghemat sekitar
   10,3 ms. Bandingkan median, 1% low dan sendatan per detik setelah HP panas. Jaga fisika
   dan kualitas gambar. Catat hasil per perangkat, termasuk saat tambahan bandwidth
   menghabiskan penghematan komputasi.

## Prototipe sungai 20261230.1

**Pertanyaan utama.** Bisakah kita mengurangi beban gambar tanah di penyeberangan
tanpa mengubah bentuk dan kilap alur ban? Sasaran awal dari 22,9 FPS ke 25,2 FPS
membutuhkan sekitar 4 ms lebih sedikit per gambar. Target 30 FPS perlu sekitar
10,3 ms. Acuan ini dari dua putaran .6 setelah restart HP. Bandingkan selalu dengan
Normal pada sesi dan resolusi yang sama.

**Bukti dari salinan riset .7.** Di 11,04 m dari awal Crossing, 109.318 dari 299.966
piksel tanah beralih dari jalur dasar sungai ringan karena kotak uInk. Hanya 16.800
di antaranya punya data tapak pada sampel tengah. Kotak juga mengubah material tanah
di sekitarnya. Dua sampel tetangga menentukan tepian alur. Jangan menghapus kotak
hanya dari data sampel tengah. Pada tujuh gambar rute, simulasi petak 0,5 m menandai
127.778 dari 365.078 pemeriksaan detail bisa dilewati, tanpa kehilangan sinyal
di tiga sampel dalam rangkaian ini. Persentase itu mengukur cakupan kerja tertentu
sebelum lapisan air. Keuntungan FPS masih harus diukur di perangkat.

**River test saat menyetir.** Resolusi mengikuti kondisi saat tes dimulai.
Setiap sesi menjalankan 20 frame pemanasan lalu 62 frame dengan jam simulasi
23 Hz. Waktu layar aktual berasal dari requestAnimationFrame. Ban dicetak setiap
empat frame, jadi penguncian jam menjaga jarak dan jumlah cetakan lebih sebanding.
Efek partikel masih bisa berbeda secara acak. Ini uji beban terkontrol. Ulangi
dengan jam normal dalam Speed test sebelum mengaktifkan kandidat di permainan.

- Crossing membandingkan Normal, Tiles dan Soft bed dalam enam putaran, seluruh
  permutasi. Laporan memakai median perubahan FPS berpasangan dan jumlah kemenangan.
- Tiles menguji peta 64 × 64 bit, 512 byte, dililitkan mengikuti ownT. Tandai batas
  cetakan ditambah 15 cm. Bersihkan pita yang ikut terhapus saat peta bergerak.
  Lewati hanya tiga pembacaan ownT di fragmen kosong setelah pergeseran koordinat.
  Periksa biaya pengiriman uniform dan percabangan. Jalur ini tidak mengubah bed.
- Soft bed menguji ide visual terpisah. Cetakan tambahan mengisi kanal alfa ownT
  lewat MAX dengan pinggir memudar dari 64 hingga 105 cm terhadap garis roda.
  Pertahankan RGB, bentuk tanah, bayangan kontak dan tepian genangan. Gunakan
  alfa untuk memilih material dasar sungai mengikuti tiap jalur roda. Ada tambahan
  kerja saat mencetak dan membaca alfa. Tidak ada slot sampler baru.
- Delapan sesi kontrol mengapit 18 sesi di atas. Di River (diam) dan Control (rute
  Crossing), Normal dibandingkan dengan Flat ground dua kali dengan urutan dibalik.
  Tanah sengaja berwarna polos sebentar. Shader simpul, jumlah segitiga dan depth
  tetap. Pada komputer di 11,04 m totalnya 215 panggilan, 439.058 segitiga untuk
  keempat mode. Selisih waktu kontrol hanya petunjuk batas penghematan material.
- Jika EXT_disjoint_timer_query_webgl2 tersedia, ukur panggilan gambar utama
  setiap lima frame agar bergeser terhadap jadwal pencetakan. Hasil dibaca kemudian,
  sampel tertunda dibuang saat disjoint. Pembaruan peta jejak berada di luar timer.
  FPS mencakup seluruh frame. GPU n/a wajar bila pengukur tidak tersedia.

**Perbandingan gambar.** Chromium SwiftShader 1100 × 494, POM 0, kamera dan peta
jejak sama di tiap pasangan. Tabel memakai selisih kanal RGB maksimum per piksel
terhadap Normal. Jalur visual diambil dengan cetakan alfa dan data petak disiapkan
bersama demi perbandingan posisi yang persis sama. Pengukuran HP menjalankan
masing-masing kandidat sendiri.

| Jarak | Piksel berbeda Tiles | Maksimum dari 255 | Piksel berbeda Soft bed | Maksimum dari 255 |
|---|---:|---:|---:|---:|
| 4,25 m | 41 | 3 | 33.737 | 25 |
| 11,04 m | 10 | 1 | 69.860 | 17 |
| 13,21 m | 6 | 1 | 76.438 | 17 |

Perbedaan Soft bed terlihat halus di belakang jeep. Perlu penilaian pada layar HP.
Uji putar balik, kamera rendah, tepi tekstur, POM aktif dan riwayat lebih dari
32 m sebelum penerapan luas. Ambil dua sesi termasuk HP hangat. Kejar median
kenaikan minimal 10% dan 5/6 kemenangan konsisten tanpa penurunan 1% low atau
sendatan berulang. Tolak penurunan 4% di lumpur. Toleransi 1–2% hanya bila
manfaat lain cukup besar. Jika kontrol material jauh lebih cepat tetapi kedua
prototipe hanya berbeda sedikit, prioritaskan pemisahan material statis tepi
sungai dan detail dinamis seperti rencana sebelumnya.

Validasi lokal tambahan memakai 300.000 koordinat sampel pada 1.000 cetakan
dengan posisi dan arah berbeda, termasuk pita yang membungkus batas peta.
Penanda petak tidak melewatkan sampel dalam uji CPU tersebut. Pengujian
otomatis river.js dengan muatan mencatat 60 cetakan dan 13,26 m per sesi
di semua 18 penyeberangan utama. Waktu layar dan GPU pada pengujian ini
disimulasikan untuk memeriksa laporan, urutan dan pemulihan. Uji WebGL
terpisah di Chromium mengembalikan hasil timer asinkron. Belum ada data GPU HP.

## Kestabilan tanah 20261230.2

Gejala awal paling terlihat saat melihat alur basah dari belakang jeep. Di versi
lama, petak 10 × 10 m mempunyai satu pusat untuk posisi grid sekaligus kekuatan
relief. Begitu pusat bergeser 31,25 cm, tinggi tanah di seluruh pita pinggir
langsung berubah. Titik kasar di bawahnya juga langsung turun atau naik 80 cm.
Pada arah tertentu pusat detail berada di depan kendaraan sehingga daerah
peralihan persis melewati alur di belakang. Pola itu sudah ada sejak ea3b5fa.

- Sekarang uGrid bergeser mengikuti kelipatan 15,625 cm. Simpul di area yang
  bertumpang tindih tetap di koordinat dunia yang sama. uPatch mengikuti posisi
  tanpa pembulatan, bergeser sampai 1,55 m dari jeep ke arah kamera. Pertahankan
  kondisi ini saat mengubah kamera atau shader pengujian.
- Kekuatan relief tetap penuh sampai 3,65 m dari pusat pada kedua sumbu. Batas
  luarnya 5 m dikurangi setengah langkah grid. Ini menjaga simpul tepi tepat
  di permukaan dasar walau pusat halus berada di tengah dua posisi grid.
  Permukaan kasar mulai turun secara bertahap dengan jarak aman satu sel
  1,25 m. Besar penurunan maksimum tetap 0,8 m seperti asumsi culling.
- updateRutTips menghubungkan cetakan terakhir dan posisi kontak roda dari
  placeShadow untuk sementara. Lekukan hanya dihitung di vertex lokal saat ada
  kontak di lumpur dan jaraknya 8 cm sampai 1,5 m. Tidak ada pembacaan roda
  Rapier tambahan. Cetakan permanen dan peta tetap diperbarui setiap empat
  frame. Bentuk timbul sesaat ini tidak mengubah warna atau pola karet permanen.
- Biaya ekstra mencakup hitungan pusat, peralihan tinggi pada simpul tanah,
  empat titik kontak dan hitungan alur sementara jika aktif. Tetap 4.225 simpul
  dan 8.192 segitiga pada petak detail, tanpa tekstur baru atau pass tambahan.
  Jumlah segitiga seluruh adegan bisa berubah menurut pandangan. Biaya GPU
  dan FPS Android perlu diukur dengan Speed test biasa, terutama Mud launch,
  Driving dan Crossing, dan dibandingkan dalam kondisi HP serupa.

### Pengukuran kamera diam di Chromium

Kamera, jeep, waktu dan bekas ban tetap di setiap pasangan gambar, POM 0,
1100 × 494. Geser pusat detail sejauh 31,25 cm ke arah X negatif, lalu hitung
piksel dengan perubahan lebih dari 8 pada satu kanal RGB dari 255. Angka lama
berasal dari 20261229.7 dengan logika pusat yang sama seperti 20261230.1.
Uji baru memisahkan perubahan petak dari lekukan sementara di bawah ban.
Posisi jeep antarpengambilan versi lama dan baru berbeda kurang dari 1 cm.
Ini ukuran perubahan gambar khusus tes tersebut. Tidak menyatakan perubahan
FPS atau persentase kualitas keseluruhan.

| Kamera di rute hutan 64 m | Lama | Baru | Penurunan |
|---|---:|---:|---:|
| Berkendara, lumpur | 9.638 | 4.761 | 50,6% |
| Rendah, alur ban | 41.916 | 2.366 | 94,4% |

Kontrol render ulang tanpa pergeseran menghasilkan nol piksel di atas ambang.
Untuk sudut rendah, ambil 35 kali empat langkah maju dengan ruts, tahan 55
langkah lalu posisikan kamera 6 m di belakang dan 1,55 m lebih tinggi, arahkan
ke titik 2 m di belakang dan 14 cm di atas posisi jeep. Uji batas grid
terpisah memakai dua posisi pusat masing-masing 0,5 mm dari titik pembulatan
yang sama pada sumbu X. Masih ada 211 piksel di atas ambang pada sudut biasa
dan 306 di kamera rendah. Periksa sisi luar petak, perubahan material antara
dua grid, lereng, kamera diputar dan zoom sebelum menyimpulkan semua sisa
perubahan berasal dari satu penyebab. Jangan mengurangi kedalaman alur.

### Uji sambungan jejak saat melaju

Di Chromium dengan POM 0, mulai di FOREST 64 m, arah FOREST.dir(64). Gunakan
prepareRun, 20 frame pemanasan dan 40 frame uji dengan jam simulasi 23 Hz.
Kecepatan awal 5 m/detik dengan gas aktif saat di bawah 5 m/detik. Simulasikan
langkah dunia dan gambar cetakan ke tekstur secara normal. Saat memeriksa
hasil, hentikan hanya render adegan utama di luar frame pilihan.

- Jeep maju 8,24 m. Ada 156 langkah termasuk pemanasan. Pada bagian melaju,
  9 frame menghasilkan 36 cetakan. Di 31 frame lainnya keempat segmen
  sementara mencapai titik kontak dalam toleransi 0,1 mm. Ini pengukuran
  koordinat masukan shader. Permukaan akhir masih mengikuti jarak simpul.
- Bandingkan frame ke-32 dengan dan tanpa hasTips, tanpa melangkahkan dunia.
  Keduanya menghasilkan 136 panggilan gambar dan 306.843 segitiga. Ada 189
  piksel di atas ambang perubahan 8/255, di sekitar roda. Bandingkan dengan
  frame ke-33 saat cetakan permanen masuk. Biaya hitung shader tetap perlu
  diukur di perangkat.
- Uji logika terpisah dengan input buatan memeriksa 1.501 jarak dari 0 sampai
  1,5 m, arah maju/mundur, lompatan jauh, kontak hilang, tanah kering, rawa
  dan mode tanpa cetakan. Ulangi saat mengubah updateRutTips. Verifikasi juga
  belokan dan roda yang terangkat dalam game sebelum memperluas efek.

## River test HP 20261230.2

Satu sesi Android, 1100 × 494 tetap, Rusty, Sharp, POM 0, Ford HD aktif,
tanpa muatan. Kondisi panas dan baterai tidak dilaporkan. Simulasi tetap
23 Hz, FPS dari interval tampilan nyata. Timer GPU tidak tersedia.
Setiap putaran mengukur 62 frame. River diam 0,01 m tanpa cetakan.
Control dan Crossing masing-masing 13,21 m dan 60 cetakan setiap putaran.

| Lokasi dan mode | FPS | FPS per putaran | 1% low | >50 / >100 ms | Maks ms | CPU fisika / persiapan / gambar (ms per frame) |
|---|---:|---|---:|---|---:|---|
| River Normal | 25,0 | 25,0 / 25,0 | 15,0 | 7 / 0 | 67 | 13,45 / 1,75 / 5,94 |
| River Flat ground | 38,9 | 41,3 / 36,8 | 20,0 | 0 / 0 | 50 | 11,06 / 1,50 / 4,99 |
| Control Normal | 22,5 | 22,4 / 22,7 | 10,9 | 36 / 0 | 100 | 13,07 / 2,18 / 6,35 |
| Control Flat ground | 35,4 | 36,5 / 34,4 | 15,0 | 7 / 0 | 67 | 11,67 / 1,90 / 5,28 |
| Crossing Normal | 22,5 | 22,5 / 22,4 / 22,5 / 22,7 / 22,5 / 22,1 | 10,0 | 83 / 3 | 100 | 13,97 / 2,18 / 6,19 |
| Crossing Tiles | 22,5 | 22,5 / 22,7 / 22,4 / 23,0 / 22,3 / 22,3 | 10,0 | 90 / 0 | 100 | 14,26 / 2,28 / 6,24 |
| Crossing Soft bed | 23,4 | 22,7 / 23,7 / 23,5 / 23,4 / 23,3 / 23,7 | 12,0 | 72 / 0 | 84 | 14,18 / 2,22 / 6,15 |

- Median selisih berpasangan dari laporan HP untuk Crossing adalah Tiles +0,3% (3/6), Soft bed +3,8% (6/6).
  Tiles diparkir. Pertahankan Soft bed sebagai pembanding di mode tes.
  Sendatan di atas 50 ms turun dari sekitar 5,0 ke 4,5 per detik pada
  Soft bed. Belum mencapai target kenaikan 10% dalam dua sesi.
- Flat ground menang 2/2 di River (+56,5%) dan Control (+57,3%). Kontrol
  ini mengganti material tanah dengan warna polos. Selisih waktu layar
  saat menyeberang sekitar 16,2 ms per frame. Belum diketahui berapa
  yang dapat dihemat tanpa mengubah gambar. Jangan aktifkan mode polos.
- Dari 22,5 menuju 30 FPS perlu menghemat sekitar 11,1 ms per frame.
  Eksperimen pertama di area 44 × 44 m sebaiknya mengukur campuran dasar
  dryT, mudT dan nDry di groundMat. Pisahkan uji tepi dari bagian terendam
  agar biaya masing-masing terlihat. Periksa pemakaian fordAB dan fordC
  yang sudah dihitung sebelumnya. Jaga relief, jejak, kilap dan cahaya
  dinamis. Uji terlebih dahulu di mode pembanding, dengan kamera tetap
  dan bergerak. Jika gambar berubah, periksa batas petak dan detail dekat
  ban sebelum menilai hasil FPS. Target awal 4 ms hanya langkah pertama.

## Petak sungai 20261230.3

Tujuan eksperimen adalah mengukur potensi menghemat 4 ms per gambar
di sekitar jeep. River test masih 26 sesi. Tiles dipensiunkan setelah
hasil +0,3% pada .2. Kodenya tersedia di revisi 955dd04. Soft bed tetap.
Permainan biasa tidak menyiapkan peta baru.

- Flat patch mengganti material petak detail 10 × 10 m di dekat jeep
  dengan warna polos. Bentuk tanah dan geometri lain tetap. Ini mengukur
  potensi di petak dekat. Flat ground di .2 mencakup seluruh tanah. Jangan
  mengurangkan hasil dua versi untuk menebak waktu GPU tanah jauh.
- Cached patch memakai bakeRiverBase sekali saat mode ini pertama dipilih.
  Dua tekstur RGBA8 1536 × 1536 mencakup 44 × 44 m berpusat pada FORD.
  UV dihitung dari posisi dunia dikurangi pusat, dibagi 44 lalu ditambah
  0,5. Biaya sekitar 24 MiB termasuk mipmap, sebelum biaya driver.
  Persiapan ini berada di luar pengukuran FPS. Tekstur dilepas saat
  selesai atau dibatalkan. Periksa waktu persiapan dan tekanan memori di HP.
- baseMix menyimpan akar warna campuran batu dan tanah kering serta tinggi
  detail. baseBump menyimpan arah permukaan XY yang dipetakan dari ±1,7
  ke 0–1 dan bobot lumpur. PATCH_CACHE hanya mengganti sampel material
  dasar pada petak dekat. Tekstur lumpur, butiran halus, bentuk alur,
  kontak roda, kilap, cahaya, air dan peta fordAB/fordC tetap dinamis.
  Ketelitian peta sekitar 2,86 cm per texel. Penyaringan, pembulatan,
  sudut pandang dan pergeseran koordinat di jejak bisa mengubah gambar.
  Jangan menyebut hasil identik sebelum perbandingan. Jalur tes dibatasi
  di dalam peta. Gameplay bebas memerlukan transisi dan pengelolaan batas.
- Gunakan hasil Control untuk memutuskan arah. Jika Flat patch membantu
  sedikit, pindahkan eksperimen ke material di luar petak dekat. Jika
  Flat patch sangat membantu tetapi Cached patch lemah, pisahkan biaya
  fordAB/fordC, pencahayaan basah, detail tepi dan dasar terendam.
  Uji di tepi kering dan di air pada posisi tetap. Tes .3 membedakan
  petak dekat dari seluruh medan, belum mengisolasi kedua jenis permukaan.
  Jika Cached patch menang, periksa mutu saat bergerak, memori dan
  keuntungan pada HP hangat sesuai urutan optimasi di atas.

### Hasil gambar petak sungai di Chromium

Rute FOREST 660 m, Rusty, tanpa muatan, POM 0, Ford HD aktif, 1100 × 494.
Lihat [alat pengambilan gambar](tools/README.md#gambar-river-test). Per
baris, bandingkan Normal dengan Cached patch dan ulangi Normal setelah
mengganti material tanpa mengubah posisi. Ambang yang digunakan pada tes
tanah adalah perubahan lebih dari 8 dari 255 pada setidaknya satu kanal RGB.

| Frame | Cetakan | Maks. selisih kontrol | Piksel Cached di atas ambang | Maks. selisih Cached | Piksel Flat di atas ambang |
|---|---:|---:|---:|---:|---:|
| 20, awal | 0 | 1 | 10.437 | 68 | 82.051 |
| 52, tengah | 28 | 2 | 3 | 9 | 14.949 |
| 82, akhir | 60 | 1 | 1 | 9 | 12.510 |

Kontrol berbeda sedikit sehingga perbandingan biner PNG gagal. Tidak ada
piksel kontrol di atas ambang. Di tepi awal, tanah dekat kamera terlihat
lebih lembut. Di tengah dan akhir, sebagian besar petak terlihat melalui air.
Flat patch menunjukkan besarnya perubahan warna jika detail dihilangkan.
Jumlah piksel berbeda tidak langsung mengukur cakupan atau waktu GPU.
Jika penghematan di HP cukup besar, uji versi yang menjaga tekstur asli
di tepi dan hanya memakai peta untuk bagian terendam. Jangan mengaktifkan
versi ini saat bermain karena perbedaan di darat belum terselesaikan.

## River test HP 20261230.3

Satu sesi, Android, Rusty, Sharp, 1100 × 494 tetap, POM 0, Ford HD aktif,
tanpa muatan. Suhu dan kondisi baterai tidak dilaporkan. Simulasi 23 Hz,
interval layar nyata. Timer GPU tidak tersedia. Tiap putaran 62 frame.
River 0,01 m tanpa cetakan. Control dan Crossing 13,21 m dan 60 cetakan
pada setiap putaran. Tidak ada frame di atas 100 ms.

| Lokasi dan mode | FPS | FPS per putaran | 1% low | >50 ms | Maks ms | CPU fisika / persiapan / gambar (ms per frame) |
|---|---:|---|---:|---:|---:|---|
| River Normal | 25,0 | 25,0 / 25,0 | 13,3 | 9 | 83 | 14,05 / 1,78 / 6,14 |
| River Flat patch | 28,0 | 28,0 / 28,0 | 17,1 | 7 | 67 | 12,71 / 1,70 / 5,81 |
| Control Normal | 22,6 | 22,5 / 22,7 | 10,0 | 29 | 100 | 13,94 / 2,27 / 6,20 |
| Control Flat patch | 26,5 | 26,8 / 26,2 | 12,0 | 24 | 84 | 13,11 / 2,13 / 5,86 |
| Crossing Normal | 22,8 | 23,4 / 22,5 / 22,5 / 22,7 / 22,3 / 23,1 | 10,0 | 88 | 100 | 14,12 / 2,18 / 6,22 |
| Crossing Cached patch | 23,9 | 25,3 / 24,0 / 23,4 / 23,5 / 23,4 / 24,0 | 11,4 | 64 | 100 | 14,02 / 2,18 / 6,09 |
| Crossing Soft bed | 23,4 | 24,0 / 23,1 / 23,5 / 23,4 / 22,8 / 23,8 | 12,0 | 69 | 84 | 14,26 / 2,30 / 6,24 |

Median selisih berpasangan dari laporan asli. Cached patch +4,4% dan Soft bed
+2,9%, masing-masing 6/6. Sendatan di atas 50 ms per detik sekitar 5,39
untuk Normal, 4,11 untuk Cached patch dan 4,34 untuk Soft bed. Cached patch
menghemat sekitar 2,02 ms per gambar secara keseluruhan. Untuk mencapai
30 FPS masih perlu 8,51 ms dari Cached patch atau 10,53 ms dari Normal.
Ini waktu layar, biaya GPU terpisah tidak diketahui.

Flat patch menang 2/2 di Control (+17,1%) dan River (+12,0%). Bahkan warna
polos pada petak dekat hanya mencapai 26,5 FPS ketika melaju. Jangan
menjumlahkan keuntungan kedua kandidat atau mengurangkan hasil Flat ground
.2 dengan Flat patch .3. Keduanya belum memenuhi sasaran 10% pada dua sesi.
Cached patch juga membutuhkan sekitar 24 MiB dan melembutkan tepi darat.

Eksperimen berikutnya khusus River test. Pertahankan petak jeep asli,
ganti hanya material tanah di luar petak dengan warna polos sebagai kontrol.
Bandingkan Normal, petak dekat polos dan tanah luar polos dalam enam urutan
berimbang pada jalur yang sama. Pertahankan geometri, air, jejak dan fisika.
Jika kontrol luar menang besar, pisahkan petak yang memakai FORD dari
petak biasa lalu uji pengurangan hitungan statis di kelompok termahal.
Jika hasilnya kecil, uji biaya geometri dan penutupan objek. Simpan
pembanding Normal dan jangan aktifkan mode diagnostik saat bermain.

## Uji tanah luar 20261230.4

Tahap 1 saja sesuai permintaan pemilik. Ukur biaya material di dua bagian
tanah. Ketiga mode memakai posisi kamera dan rute tes yang sama.

| Mode | Petak dekat 10 × 10 m | Tanah dasar di sekitarnya |
|---|---|---|
| Normal | Asli | Asli |
| Flat patch | Polos | Asli |
| Flat outer | Asli | Polos |

makeRiverTrial menukar shader warna sementara. Semua varian petak dekat
dan kedua tingkat detail tanah luar memakai shader posisi, geometri, data
kontak, pengaturan kedalaman serta urutan gambar semula. Lapisan air,
vegetasi dan jeep tetap aktif. Kategori luar mencakup mesh tanah dasar
yang juga membentang di bawah petak dekat, dengan uji kedalaman semula.
Ini pengukuran berdasarkan mesh, bukan radius jarak pandang. Hasil
mencakup pengaruh penggantian shader terhadap keseluruhan frame.

- River mengukur jeep diam dua kali tiap mode, sekali sebelum dan sekali
  sesudah rangkaian Crossing dengan urutan dibalik. Crossing mengukur
  enam putaran dari semua permutasi tiga mode. Total 24 sesi. Setiap
  sesi memuat 20 frame pemanasan dan 62 frame pengukuran. Simulasi 23 Hz.
- Time saved adalah median dari selisih 1000/FPS Normal dikurangi
  1000/FPS diagnostik dalam setiap putaran. Angka positif berarti lebih
  cepat. Persentase memakai median perubahan FPS berpasangan. Jangan
  menjumlahkan penghematan dua mode. Timer GPU bisa tidak tersedia.
- Bandingkan jarak, cetakan, kemenangan, 1% low dan frekuensi sendatan.
  Penghematan mode polos menunjukkan bagian yang layak diselidiki.
  Tampilan polos tidak layak dimainkan dan bukan target mutu akhir.
  Jika penghematan luar konsisten, ukur pemisahan material wilayah
  penyeberangan dari tanah lainnya pada tahap berikutnya. Jika kecil,
  tinjau geometri dan objek tertutup dahulu. Jangan mengerjakan beberapa
  tahap sekaligus. Hasil Android dicatat di bawah.
- Versi pembanding `875a85c` masih menyimpan dua kandidat terdahulu.
  Tes .4 tidak membuat peta Cached patch 24 MiB atau jejak tambahan
  untuk Soft bed. Jangan bandingkan FPS lintas sesi sebagai bukti utama.

### Kontrol gambar tanah luar

Chromium 1100 × 494, POM 0, tiga titik pada jalur yang sama. Jumlah
panggilan gambar dan segitiga tetap sama untuk ketiga mode di setiap
titik. Dibandingkan dengan Normal pada frame yang sama, hitung piksel
dengan selisih di atas 8/255 pada sedikitnya satu kanal RGB.

| Frame | Panggilan | Segitiga | Flat patch | Flat outer |
|---|---:|---:|---:|---:|
| 20 | 217 | 450.086 | 82.051 | 107.946 |
| 52 | 219 | 452.462 | 15.159 | 64.551 |
| 82 | 211 | 418.280 | 13.216 | 105.379 |

Ulangan Normal setelah pergantian material berbeda maksimum 1/255.
Antarversi .3 dan .4, gambar Normal pertama berbeda maksimum 1/255.
Saat bergerak ada 5.793 dan 5.322 piksel di atas ambang, terutama di
sekitar percikan. Posisi partikel dapat berubah karena urutan pemakaian
Math.random berbeda saat membuat material. Gunakan perbandingan di dalam
satu frame untuk menilai pemisahan tanah. Jangan menyimpulkan biaya GPU
dari jumlah piksel atau menyatakan gambar bergerak identik antarversi.

Pada frame 20 ada pita sempit di sisi kiri depan layar. Saat berganti
mode, yang terlihat polos bergantian antara petak dekat dan tanah dasar.
Jika meneliti sisa kedipan, kunci kamera dan geser pusat detail di tepi
sungai, periksa tinggi permukaan serta peralihan dua mesh. Hubungan
dengan keluhan tanah bergerak masih hipotesis. Tidak ada perbaikan
peralihan atau perubahan grafis gameplay di tahap ini.

## River test HP 20261230.4

Satu sesi Android, Rusty, Sharp, POM 0, Ford HD aktif, tanpa muatan,
1100 × 494 tetap. Kondisi baterai dan suhu tidak dilaporkan. Simulasi
23 Hz, interval layar nyata, timer GPU tidak tersedia. River dua putaran
per mode (124 frame, 0,01 m dan nol cetakan per putaran). Crossing enam
putaran per mode (372 frame, 13,21 m dan 60 cetakan setiap putaran).

| Lokasi dan mode | FPS | FPS per putaran | 1% low | >50 / >100 ms | Maks ms | CPU fisika / persiapan / gambar (ms per frame) |
|---|---:|---|---:|---|---:|---|
| River Normal | 24,9 | 25,0 / 24,8 | 15,0 | 11 / 0 | 67 | 14,09 / 1,80 / 5,99 |
| River Flat patch | 28,0 | 28,2 / 27,8 | 20,0 | 4 / 0 | 50 | 13,10 / 1,66 / 5,81 |
| River Flat outer | 34,8 | 35,8 / 33,8 | 17,1 | 3 / 0 | 67 | 11,82 / 1,57 / 5,25 |
| Crossing Normal | 22,8 | 23,1 / 22,5 / 23,1 / 23,1 / 21,9 / 23,1 | 10,9 | 87 / 1 | 100 | 13,97 / 2,28 / 6,29 |
| Crossing Flat patch | 26,3 | 26,4 / 25,7 / 26,4 / 26,4 / 26,4 / 26,8 | 12,0 | 57 / 0 | 83 | 12,89 / 2,07 / 5,81 |
| Crossing Flat outer | 31,4 | 31,0 / 31,0 / 31,5 / 32,1 / 31,0 / 31,8 | 15,0 | 19 / 0 | 67 | 12,05 / 2,03 / 5,53 |

Median berpasangan terhadap Normal dari laporan asli.

| Lokasi | Flat patch | Flat outer |
|---|---|---|
| River | +12,4%, 4,44 ms, 2/2 | +39,8%, 11,42 ms, 2/2 |
| Crossing | +14,2%, 5,38 ms, 6/6 | +37,6%, 11,96 ms, 6/6 |

Saat menyeberang, penghematan waktu layar Flat outer sekitar 2,22 kali
Flat patch. Frekuensi frame di atas 50 ms turun dari sekitar 5,33 menjadi
1,60 per detik. Target rata-rata 30 FPS dari 22,8 FPS membutuhkan sekitar
10,53 ms per gambar. Bahkan Flat outer masih mencatat 1% low 15 FPS.
Warna polos menghilangkan detail sehingga hasil ini hanya menunjukkan
potensi. Angka waktu CPU tidak mengisolasi biaya GPU.

### Usulan tahap 2

Pertahankan petak dekat, resolusi, fisika, air dan jejak. Dalam River test
pisahkan kelompok tanah luar dengan material penyeberangan (groundFordMat)
dari tanah luar biasa (groundMat). Uji Normal dan satu kelompok polos
bergantian dengan enam urutan seimbang. Catat kedua tingkat detail dan
cek cakupan lewat tangkapan layar. Pengelompokan berdasarkan material
mesh, bukan jarak atau kedalaman air. Jangan menjumlahkan hasil. Pilih
kelompok yang paling menjanjikan untuk prototipe perhitungan di muka.
Tuntut perbandingan gambar dan pengukuran HP sebelum aktivasi di gameplay.

## Rencana game sirkuit Android

Proyek masa depan yang terpisah dari Red Summit. Tujuan awalnya satu
segmen sirkuit orisinal yang terlihat realistis dan dapat dimainkan
dengan lancar di HP acuan. Pilihan engine mengikuti [uji portabilitas](#persiapan-migrasi-ke-godot-atau-engine-lain).

1. Buat lintasan uji dengan trek lurus cepat, tikungan tertutup tribun,
   kerb dan aspal basah. Rekam putaran dengan kamera kokpit dan belakang.
   Tetapkan acuan visual dan waktu frame sebelum menambah teknik baru.
2. Uji daftar objek yang mungkin terlihat per segmen, lalu saring sesuai
   kamera aktual. Muat aset di depan berdasarkan kecepatan dan arah.
   Siapkan cadangan untuk mobil berputar, keluar lintasan atau mundur.
3. Hitung pencahayaan tidak langsung dan bayangan statis sebelum bermain.
   Pisahkan lapisan aspal, marka dan kerb dari karet ban, air, mobil,
   bayangan bergerak dan pantulan. Uji pantulan statis lokal bersama
   pantulan dinamis terbatas pada bodi, kaca dan aspal basah.
4. Gunakan fotogrametri berlisensi dan aset GLB. Bandingkan tekstur
   bertingkat biasa dengan pemuatan halaman tekstur sesuai kebutuhan.
   Pantau kilau garis tipis, perubahan detail dan tekstur yang terlambat
   saat melaju cepat. Validasi ulang fisika ban, pengereman dan kerb.
5. Adaptasi tes A/B Red Summit pada HP yang sama, resolusi tetap, kondisi
   dingin dan hangat. Ukur FPS, 1% low, sendatan per detik, puncak memori,
   waktu muat dan gambar di titik yang sama. Kejar 30 FPS stabil dahulu.
   Putuskan kelayakan ekspansi setelah satu segmen terbukti.

Untuk setiap teknik Red Summit yang lolos uji, catat rumus, data yang
dibutuhkan, biaya, batas, contoh pemakaian di sirkuit dan hal yang perlu
diuji ulang. Pisahkan hasil terukur dari usulan. Keuntungan FPS di sungai
tidak otomatis berlaku di sirkuit.

## Kelompok tanah luar 20261230.5

Pada .4, memoloskan seluruh tanah luar menghemat median 11,96 ms per gambar
saat menyeberang. Tujuan .5 adalah menemukan kelompok material yang layak
diteliti lebih dahulu. Kedua mode polos hanya untuk diagnosis.

- Flat ford mengganti warna semua mesh luar yang memakai groundFordMat.
  Penentunya adalah perpotongan petak 40 × 40 m dengan daerah uji
  44 × 44 m di sekitar FORD. Satu petak dapat memuat tanah kering.
- Flat regular mengganti warna kelompok groundMat. Kelompok ini dapat
  mencakup tepian air atau rute lain. Ini pembagian berdasarkan material.
- Normal tidak mengganti apa pun. Kedua tingkat detail mesh mengikuti
  kelompok aslinya. Semua mode mempertahankan shader posisi, geometri,
  tekstur jejak, petak dekat 10 × 10 m, kendaraan dan permukaan air.
  Warna yang terlihat melalui air bisa berbeda karena dasar sungai berubah.
- River menguji dua urutan berlawanan saat diam. Crossing menguji enam
  permutasi ketiga mode. Periksa jarak, cetakan, median Time saved,
  kemenangan, 1% low dan sendatan per detik. Waktu layar mencakup seluruh
  frame. Jangan jumlahkan hasil, bandingkan langsung dengan Normal dalam
  sesi yang sama dan jangan menafsirkan hasil sebagai biaya per piksel.
- Jika Flat ford menghemat lebih banyak secara konsisten, periksa campuran
  material sebelum fordAB dan fordC. Jika Flat regular lebih besar, periksa
  tekstur dan pencahayaan tanah biasa di luar area detail. Jika berdekatan,
  ulangi saat HP hangat. Pilih satu kelompok untuk percobaan perhitungan
  di muka setelah hasil HP tersedia. Belum ada perubahan permanen.
- Penerapan di sirkuit bisa memisahkan aspal, bahu lintasan dan tribun
  dengan cara serupa. Gunakan satu putaran rekaman yang sama untuk
  mengukur setiap kelompok. Besar manfaatnya perlu diuji terpisah.

### Kontrol visual tahap 2

Chromium 1100 × 494, POM 0, ambang perubahan lebih dari 8/255 pada
sedikitnya satu kanal RGB. Bandingkan setiap mode dengan Normal pada
frame yang sama sesuai [petunjuk tes](tools/README.md#gambar-river-test).

| Frame | Piksel berubah Flat ford | Piksel berubah Flat regular | Panggilan gambar | Segitiga |
|---|---:|---:|---:|---:|
| 20 | 101.334 | 6.817 | 217 | 450.086 |
| 52 | 57.701 | 7.071 | 219 | 452.462 |
| 82 | 97.804 | 8.183 | 211 | 418.280 |

Jumlah panggilan gambar dan segitiga tetap sama di ketiga mode pada
setiap titik. Kontrol Normal yang diulang berselisih maksimum 1/255.
Gambar awal Normal .4 dan .5 juga berbeda maksimum 1/255. Saat bergerak,
6.803 dan 5.281 piksel berbeda di atas ambang antarversi. Percikan
memakai angka acak, sehingga pengambilan antarversi tidak menjamin
partikel identik. Dalam satu frame kedua kelompok dibedakan berdasarkan
material asli tiap mesh. Kelompok FORD terlihat lebih luas di layar.
Ukur dampak waktunya di HP sebelum memutuskan teknik optimasi.

## Pemeriksaan pita tepi sungai

31 Desember 2026, versi 20261230.5. Chromium, 1100 × 494, FOREST 660,
frame 20, nol cetakan. Lihat [alat tes](tools/README.md#pemeriksaan-tanah).
Flat ford sengaja mewarnai tanah luar dengan cokelat. Di bawah tangga,
pada y=400, petak detail sendiri menutup x=116 sampai 339 dalam area tes.
Dengan tanah dasar aktif, detail terlihat pada x=116–145 dan 260–339.
Sampel x=100, 125, 160, 275 cocok dengan urutan dasar/detail/dasar/detail
di tangkapan Flat ford dan kebalikannya di Flat patch.

- Pada 59.160 piksel kiri bawah tidak ada celah kosong. Dari 39.927 piksel
  yang tertutup penuh oleh kedua lapisan saat dirender terpisah, dasar tampil
  di depan pada 19.902 piksel. Saat perubahan tinggi detail dinolkan khusus
  untuk diagnosis, detail kembali terlihat pada 19.901 dari 19.902 piksel itu.
  Di tepi, dasar baru diturunkan bertahap dari jarak 1,25 m ke dalam.
  Relief batu dan gumpalan dapat turun lebih rendah meski belum ada jejak.
- Kamera, jeep, waktu tetap. Render ulang identik. Geser pusat 31,25 cm di X
  atau Z mengubah masing-masing 305 atau 18.060 piksel lebih dari 8 tingkat
  pada setidaknya satu kanal RGB tanah. Hanya 2 atau 3.575 di antaranya juga
  berganti lapisan secara penuh. Jangan kaitkan semua perubahan dengan pita.
- Geser 1 mm melintasi batas pembulatan X atau Z mengubah warna di 2 atau
  241 piksel. Di Z, 2.813 piksel berganti lapisan penuh, semuanya di batas
  cakupan petak. Ini risiko perubahan mendadak saat berkendara. Belum diuji
  dalam gerak di Android. Tumpang tindih di layar tidak mengukur biaya GPU.

Eksperimen berikutnya di salinan tes saja. Coba sambungan yang menyamakan
tinggi kedua permukaan di tepi dan mempertahankan relief di bagian dalam.
Uji batas X/Z, lereng, jejak dalam, kamera rendah serta adegan lengkap.
Periksa lubang, kedipan dan ketajaman sebelum uji A/B HP. Jangan membuang
tanah dasar secara membabi buta. Tetap tunggu River test .5 untuk memilih
kelompok shader tanah luar pada tahap 3.


## Pemisahan lereng 20261231.1

Tahap 3, acuan `250d7be`. Pemilik meminta lanjut langsung. Data HP .4
mengukur batas potensi tanah luar polos. Luas piksel pada .5 membantu
memilih kandidat, belum menunjukkan waktu GPU. Flat regular diarsipkan
di .5 agar tes baru tetap 24 putaran. Flat ford tetap menjadi pembanding
diagnostik berwarna cokelat. Bandingkan **Slope split** dengan Normal.

- Saat River test dimulai, siapkan indeks kedua tingkat detail khusus
  kelompok FORD untuk setiap kombinasi kuadran. Semua segitiga asli
  dipakai. Bila ketiga normal simpul punya komponen Y > 0,934, interpolasi
  normal satuan yang dinormalisasi kembali tetap di atas ambang batu 0,93.
  Pakai varian LEVEL_PATCH yang melewati hitungan tebing dan membatasi
  evaluasi bayangan jeep pada jangkauan yang sudah dihitung. Di lereng
  lainnya pakai material asli. Jangan terapkan aturan ini pada permukaan
  dengan normal yang berubah di shader tanpa memeriksa ulang batasnya.
- Pengelompokan memakai memori sementara dan bisa menambah panggilan
  gambar. Ketika tes ditutup atau dibatalkan, pulihkan material dan
  geometri asli lalu lepaskan salinan. Petak detail, air, resolusi,
  fisika dan penyimpanan tetap memakai kode sebelumnya. Pita di bawah
  tangga ditangani terpisah.
- Di HP uji Rusty, Sharp, POM 0, Ford HD aktif, tanpa muatan, 1100 × 494
  bila tersedia. Catat dua sesi termasuk HP hangat. Periksa 1% low dan
  sendatan. Target Crossing +10% dengan minimal 5/6 kemenangan per sesi.
  Jika lemah meski Flat ford unggul, ukur campuran warna dan normal tetap
  di area 44 × 44 m sebelum mencoba cache. Jika kuat, uji berkendara
  normal dan dampak di lumpur sebelum mengaktifkannya untuk bermain.

### Kontrol visual tahap 3

Chromium 1100 × 494. Tiga titik dengan POM 0 dan 1. Angka per baris
berlaku untuk kedua pengaturan. Kontrol Normal ulang maksimum 5/255.
Pemeriksaan 128 kombinasi mesh dan mask lulus pada pengambilan POM 1.

| Frame | Cetakan | Segitiga per mode | Panggilan Normal → Slope split | Piksel >8/255 | Selisih puncak |
|---|---:|---:|---:|---:|---:|
| 20 | 0 | 451.366 | 217 → 221 | 1 | 19 |
| 52 | 28 | 455.022 | 219 → 223 | 4 | 38 |
| 82 | 60 | 421.480 | 211 → 215 | 3 | 11 |

Perbandingan ketat gagal pada kedua pengaturan. Secara visual tidak terlihat
bidang hilang pada gambar uji. Selisih di atas 8/255 muncul jauh dari jeep.
Belum terisolasi apakah urutan gambar segitiga atau perbedaan shader yang
menyebabkannya. Jika hasil HP menjanjikan, coba susunan indeks terpisah
dengan shader lengkap di kedua kelompok sebagai kontrol. Ulangi pemeriksaan
ketat sebelum mengaktifkan di gameplay. Empat panggilan gambar tambahan
bisa mengurangi manfaat. Jangan klaim kenaikan FPS dari hasil ini.


## River test HP 20261231.1

Satu sesi Android, Rusty, Sharp, 1100 × 494 tetap, POM 0, Ford HD aktif,
tanpa muatan. Simulasi 23 Hz, FPS layar nyata. HP sedang mengisi daya dan digunakan untuk
panggilan. Suhu tidak diukur. Timer GPU tidak tersedia. Penghematan adalah median selisih
waktu layar berpasangan. Setiap penyeberangan 13,21 m dan 60 cetakan.

| Lokasi dan mode | FPS | 1% low | >50 / >100 ms | Maks ms | Median FPS relatif | Menang | Hemat ms/frame |
|---|---:|---:|---:|---:|---:|---:|---:|
| Crossing Normal | 19,9 | 8,9 | 115 / 4 | 117 | — | — | — |
| Crossing Flat ford | 23,0 | 11,4 | 73 / 0 | 100 | +15,4% | 6/6 | 6,72 |
| Crossing Slope split | 19,7 | 7,7 | 124 / 5 | 150 | −0,5% | 2/6 | −0,27 |
| River Normal | 22,2 | 10,9 | 29 / 0 | 100 | — | — | — |
| River Flat ford | 27,0 | 13,3 | 18 / 0 | 83 | +21,4% | 2/2 | 7,93 |
| River Slope split | 22,1 | 10,0 | 26 / 1 | 100 | −0,6% | 0/2 | −0,27 |

Crossing memakai 372 frame per mode, River 124. Hentikan Slope split.
Selisih kecil bisa berasal dari variasi pengukuran. Target +10% dan 5/6
menang tidak tercapai. Empat panggilan gambar tambahan di Chromium
belum terbukti sebagai penyebab. Jangan bandingkan FPS absolut antarversi
untuk menyimpulkan regresi. Permainan normal tidak memakai Slope split.

Berikutnya uji dua varian diagnostik pada mesh FORD asli. Satu melewati
campuran warna tanah dasar, satu melewati detail normal permukaan. Pertahankan
geometri, panggilan gambar, petak dekat, air dan jejak. Catat ketergantungan
warna dan normal pada kelembapan dan tinggi. Jangan jumlahkan selisihnya.
Jika satu jalur mahal, coba hitung bagian tetapnya di muka untuk area
44 × 44 m. Pertahankan pencahayaan, kilap dan respons jejak saat berjalan.
Bahkan Flat ford hanya mencapai 23 FPS saat menyeberang. Untuk mengejar
30 FPS, perlu juga mengukur sisa beban di luar material FORD.


## Warna dan normal 20261231.2

Tahap 4. Dua mode diagnostik menggantikan Flat ford dan Slope split.
Keduanya memakai vertex shader, indeks, geometri dan uniform asli FORD.
Petak dekat jeep, material lain dan air tetap memakai kode biasa. Hanya
material tanah luar FORD di kedua tingkat detail yang diganti selama tes.
Saat selesai atau batal, pulihkan material dan lepaskan kedua varian.

- **Skip colour** mengganti campuran redT, dryT, mudT dan turfT di tanah
  landai dengan warna tetap. Warna batu terjal dan lapisan lokal fordC
  tetap dihitung. dryT masih dibaca untuk pasir dasar sungai dan variasi
  skala besar. Kelembapan dan tinggi tetap berpengaruh pada kilap dan lumpur.
- **Skip normals** melewati nDry, nMud dan detail butiran halus. Perubahan
  juga memengaruhi kilap, pantulan genangan dan sedikit kecerahan. Normal
  bentuk tanah, tebing, lapisan fordAB dan alur ban dipertahankan.
- Penghematan mencakup hitungan lanjutan yang bisa dibuang kompiler.
  Efeknya bisa saling bergantung. Jangan menjumlahkan angka kedua tes
  atau menganggap waktu layar sebagai waktu GPU. Tampilan kedua mode
  sengaja berbeda dan tidak layak dijadikan setelan bermain.

Jalankan 24 putaran otomatis seperti .1. Prioritaskan median berpasangan
Crossing, jumlah kemenangan dari enam, waktu per gambar, 1% low dan
sendatan. Ulangi sesi hangat bila selisih kecil. Jika salah satu jalur
berat, uji penyimpanan bagian tetapnya pada area 44 × 44 m, dengan masukan
dinamis tetap dihitung saat bermain. Jika keduanya lemah, isolasi lapisan
lokal FORD dan pencahayaan sebelum membuat cache. Jangan mengubah
resolusi, detail jejak atau kualitas air untuk mengejar hasil tes.

### Kontrol visual tahap 4

Chromium 1100 × 494. Jumlah piksel yang sengaja berubah lebih dari 8/255
pada satu kanal RGB dibanding Normal di frame sama. Jumlah panggilan dan
segitiga harus sama antarvarian untuk satu frame. Luas perubahan gambar
tidak mengukur biaya GPU.

| POM | Frame | Skip colour | Skip normals | Panggilan | Segitiga |
|---|---:|---:|---:|---:|---:|
| 0 | 20 | 50.863 | 12.189 | 217 | 450.086 |
| 0 | 52 | 33.902 | 1.328 | 219 | 452.462 |
| 0 | 82 | 63.721 | 5.983 | 211 | 418.280 |
| 1 | 20 | 50.929 | 12.347 | 217 | 450.086 |
| 1 | 52 | 33.902 | 1.328 | 219 | 452.462 |
| 1 | 82 | 63.721 | 5.983 | 211 | 418.280 |

Kontrol Normal berulang dalam frame yang sama berselisih maksimum 3/255.
Sesudah menonaktifkan kedua makro tes, kode shader tanah cocok dengan
versi 20261231.1. Gambar awal Normal POM 0 antarversi berselisih maksimum
2/255. Pada frame 52 dan 82 ada 7.017 dan 5.679 piksel berbeda di atas
ambang antarversi, terpusat di sekitar jeep dan percikan. Partikel dapat
berbeda antarsesi. Jangan mengklaim gambar bergerak identik antarversi.
Bandingkan mode dalam satu sesi dengan [alat gambar](tools/README.md#gambar-river-test).


## River test HP 20261231.2

Satu sesi Android, Rusty, Sharp, POM 0, Ford HD aktif, tanpa muatan,
1100 × 494 tetap, simulasi 23 Hz. Status pengisian, panggilan dan suhu
sesi ini tidak dilaporkan. Waktu GPU tidak tersedia. Selisih waktu dan
persentase adalah median berpasangan dari interval layar. Setiap putaran
Crossing menempuh 13,21 m dan membuat 60 cetakan.

| Lokasi dan mode | FPS | 1% low | >50 / >100 ms | Maks ms | Median relatif | Menang | Hemat ms/frame |
|---|---:|---:|---:|---:|---:|---:|---:|
| Crossing Normal | 23,1 | 10,4 | 86 / 1 | 100 | — | — | — |
| Crossing Skip colour | 24,1 | 12,0 | 76 / 0 | 84 | +3,6% | 6/6 | 1,48 |
| Crossing Skip normals | 23,4 | 11,4 | 81 / 0 | 100 | +0,6% | 4/6 | 0,27 |
| River Normal | 25,1 | 15,0 | 15 / 0 | 67 | — | — | — |
| River Skip colour | 26,1 | 15,0 | 10 / 0 | 67 | +3,9% | 2/2 | 1,48 |
| River Skip normals | 25,6 | 15,0 | 9 / 0 | 67 | +1,7% | 2/2 | 0,68 |

Crossing 372 frame per mode, River 124. Waktu CPU fisika Crossing
13,70 / 13,71 / 13,68 ms per frame sesuai urutan tabel. Normal .1
berlangsung dengan beban tambahan. Perbedaan 19,9 ke 23,1 FPS antar
sesi tidak membuktikan efek kode atau penyebab termal.

Untuk 30 FPS, waktu rata-rata Crossing perlu turun dari sekitar 43,29
ke 33,33 ms. Skip colour konsisten tetapi besarnya kecil terhadap
selisih 9,96 ms. Cache yang mempertahankan warna juga membutuhkan
pembacaan tekstur. Jangan anggap hasil diagnostik sebagai prediksi
manfaat cache. Jangan jumlahkan hasil dua mode.

Usulan tahap berikutnya khusus River test. Ukur terpisah lapisan lokal
fordAB/fordC pada tanah luar dan kilap serta pantulan genangan di tanah
basah. Pertahankan geometri, petak dekat, jejak, permukaan air sungai dan
rute. Catat pengaruh silang karena peta lokal juga mengatur kelembapan.
Jika keduanya lemah, ukur sisa beban tanah luar di luar kelompok FORD.
Pilih bagian tetap yang layak disimpan setelah biaya terbukti di HP.


## Lapisan sungai 20261231.3

Tahap 5 pengukuran tanah luar. Acuan `a94232b`. Menunda cache besar sampai
diketahui bagian mana yang paling berat. Tiga percobaan hanya di River test,
masing-masing dibandingkan langsung dengan Normal dalam sesi yang sama.

- **Skip maps** melewati pembacaan fordAB dan fordC pada kedua tingkat
  detail tanah luar FORD, termasuk di dasar sungai. Pasir dasar tetap ada.
  Normal relief lokal dinetralkan dan warna batu lokal dihilangkan.
  Ini sekaligus mengubah masukan kelembapan, genangan dan cahaya setempat.
  Gunakan Ford HD aktif agar perbandingan bermakna.
- **Skip reflections** melewati kilap permukaan tanah basah dan pantulan
  langit pada genangan di kelompok FORD. Kilap alur segar, cahaya riak
  di dasar, tekstur lokal dan permukaan air sungai tetap dihitung.
- **Flat regular** memberi warna cokelat polos pada kelompok tanah luar
  selain FORD. Ini kontrol keseluruhan material, termasuk area jauh dan
  bagian tanah yang terlihat di sela pohon. Klasifikasi mengikuti material
  petak asli, bukan jarak ke jeep. Geometri tetap sama.

Dalam semua mode, petak detail dekat jeep, simulasi jejak, muatan dan
air sungai memakai kode asli. Warna di bawah air bisa berubah karena dasar
terlihat melalui air. Batas material tajam saat diagnosis tidak dimaksudkan
untuk bermain. Kedua mode FORD bisa memengaruhi hitungan yang sama.
Jangan jumlahkan penghematan atau samakan dengan waktu GPU.

Empat mode × dua putaran diam dan enam putaran bergerak = 32 putaran.
Setiap urutan Crossing diikuti kebalikannya sehingga tiap pasangan
bergantian lebih dulu tiga kali. River diam mengapit Crossing dengan
urutan terbalik. Untuk HP, catat enam perbandingan, 1% low, sendatan dan
kondisi HP. Utamakan kemenangan konsisten dan waktu yang dihemat dalam
satu sesi. Jika Skip maps kuat, periksa pengemasan peta tetap dan pembacaan
yang berulang. Jika Skip reflections kuat, cari area yang pasti kering
sebelum melewati hitungan. Jika Flat regular kuat, periksa bahan tanah
biasa menurut jarak. Bila semua lemah, ukur bagian yang masih dipakai
bersama seperti pencahayaan dasar dan peta jejak. Jangan menerapkan mode
diagnostik ke gameplay.

### Kontrol visual tahap 5

Chromium 1100 × 494. Piksel berbeda dari Normal di atas 8/255 pada
satu kanal RGB dalam frame yang sama. Jumlah panggilan gambar dan
segitiga tetap sama antarvarian di setiap titik.

| POM | Frame | Skip maps | Skip reflections | Flat regular | Panggilan | Segitiga |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 20 | 36.759 | 69.018 | 6.817 | 217 | 450.086 |
| 0 | 52 | 6.626 | 15.655 | 7.071 | 219 | 452.462 |
| 0 | 82 | 18.829 | 42.092 | 8.183 | 211 | 418.280 |
| 1 | 20 | 36.867 | 69.086 | 6.817 | 217 | 450.086 |
| 1 | 52 | 6.627 | 15.655 | 7.071 | 219 | 452.462 |
| 1 | 82 | 18.829 | 42.085 | 8.183 | 211 | 418.280 |

Kontrol Normal berulang dalam satu frame berselisih maksimum 4/255.
Normal POM 0 dibanding tangkapan .2 dari sesi terpisah menghasilkan
0, 6.403 dan 5.507 piksel di atas ambang. Percikan bisa berbeda
antarsesi. Jumlah piksel tidak menunjukkan waktu GPU. Gunakan
[tes gambar](tools/README.md#gambar-river-test) untuk mengulang.


## River test HP 20261231.3

Satu sesi Android, Rusty, Sharp, 1100 × 494 tetap, POM 0, Ford HD aktif,
tanpa muatan. Simulasi 23 Hz, FPS layar nyata, timer GPU tidak tersedia.
Kondisi suhu, pengisian dan panggilan belum diketahui. Crossing 372 frame
per mode, seluruh 24 putaran bergerak 13,21 m dan 60 cetakan per putaran.
River 124 frame per mode. Persentase dan waktu adalah median berpasangan.

| Lokasi dan mode | FPS | 1% low | >50 / >100 ms | Maks ms | Median relatif | Menang | Hemat ms/frame |
|---|---:|---:|---:|---:|---:|---:|---:|
| Crossing Normal | 23,4 | 10,4 | 75 / 1 | 133 | — | — | — |
| Crossing Skip maps | 24,3 | 12,0 | 65 / 0 | 84 | +2,9% | 6/6 | 1,21 |
| Crossing Skip reflections | 23,6 | 12,0 | 78 / 0 | 84 | +1,0% | 5/6 | 0,41 |
| Crossing Flat regular | 25,2 | 12,0 | 67 / 0 | 84 | +6,7% | 6/6 | 2,69 |
| River Normal | 25,3 | 15,0 | 16 / 0 | 67 | — | — | — |
| River Skip maps | 26,2 | 10,9 | 11 / 1 | 117 | +3,6% | 2/2 | 1,34 |
| River Skip reflections | 25,7 | 13,3 | 12 / 0 | 83 | +1,4% | 2/2 | 0,53 |
| River Flat regular | 27,8 | 17,1 | 5 / 0 | 67 | +9,7% | 2/2 | 3,49 |

Flat regular menghemat waktu terbanyak di antara tiga percobaan. Kontrol
ini mengganti seluruh material tanah luar selain FORD. Dua mode lain hanya
melewati sebagian efek. Belum terbukti bahwa tanah jauh saja penyebabnya.
Skip reflections masih mempertahankan air sungai. Jumlah sendatan Crossing
di atas 50 ms naik dari 75 ke 78. Pertahankan kilap. Jangan jumlahkan
selisih atau menafsirkannya sebagai prediksi manfaat cache.

Usulan untuk dibahas dengan pemilik. Hentikan sementara tes pengurangan
efek. Gunakan penyeberangan awal sebagai contoh mutu akhir. Uji material
tanah biasa dengan pemilihan detail berdasar jarak atau ukuran di layar.
Periksa biaya geometri, perpindahan tingkat detail, tekstur saat berputar
dan perbatasan tanah. Hindari asumsi bahwa semua petak non-FORD jauh.
Secara terpisah, buat riak dan percikan mengikuti waktu kontak, kedalaman
dan laju setiap roda agar bentuk dan waktu kemunculannya bervariasi.
Bandingkan gambar dan gerak dari kamera yang sama. Ukur perubahan terpisah
dan gabungan pada HP, termasuk lumpur, 1% low dan sendatan. Pertahankan
fisika, ketajaman dan alur. Crossing butuh penghematan rata-rata sekitar
9,4 ms untuk mencapai 30 FPS dari 23,4 FPS. Belum ada jaminan mencapainya.

## Acuan visual tahap 6

Pemilik menyetujui peningkatan visual dan optimasi bersama. Kerjakan bertahap.
Mulai dari Misty Swamp, area terpisah lewat Go to swamp. Ini berbeda dari
penyeberangan FOREST 660 yang dipakai River test. Jangan gunakan FPS River
test sebagai bukti performa rawa. Gambar referensi ada di chat, tidak disalin
ke repo publik. Bila pindah chat, deskripsi ini cukup untuk mulai. Minta ulang
gambar hanya bila perlu mencocokkan visual secara langsung.

- Rawa dengan kendaraan berat dan burung. Hamparan rumput zaitun berlapis,
  semak gelap di daratan, vegetasi pendek terendam, kantong air terbuka,
  riak kecil, langit biru lembut berawan dan pepohonan jauh yang rapat.
- Rawa dengan helikopter. Matahari hangat dari samping, ujung rumput dan
  bulir keemasan, akar gelap, rumpun tumbuh tidak seragam, kabut rendah
  tipis, pantulan langit biru keabu-abuan dan tanah basah mengilap.
  Gunakan lingkungan sebagai acuan. Tidak perlu menambah kendaraan atau tokoh.
- Mobil merah di padang rumput. Cahaya siang alami, hijau kusam bercampur
  jerami dan tanah terbuka di jalur roda. Hindari hijau neon dan kabut rata.
- Pickup merah di lumpur. Pertahankan alur ban dalam. Berikutnya teliti
  air keruh dekat ban, percikan asimetris per kontak roda, busa dan riak
  yang tidak muncul serentak. Jangan mengubah fisika demi gambar.

Jaga rasio layar dan resolusi. Gunakan tekstur yang sudah ada, perhitungan
tetap sekali saat membangun rawa, dan rumpun selektif. Jangan menggeser
urutan angka acak yang menentukan letak batang, rintangan atau jangkar.
Bandingkan kamera tetap, jumlah panggilan gambar, segitiga, fisika dan
sendatan di HP. Sasaran 30 FPS masih perlu dibuktikan.

## Rawa cerah 20261231.4

Pemilik memilih siang cerah dengan kabut tipis rendah di atas air. Langit
memakai `sunflowers_puresky` dari Poly Haven (CC0), separuh atas 4096 × 1024,
301 KB, dimuat saat rawa pertama dikunjungi. Matahari foto searah dengan `SUN`.
Jika gagal dimuat (offline), langit gradasi dipakai.

- Langit digambar setelah benda padat, jadi hanya mengisi piksel terbuka.
- `fogFar` di bawah 150 menandai rawa dan mengatur tebal kabut. 100 sama
  dengan kabut lama. Rawa cerah memakai 26.
- Di atas 66 m batang pohon diganti versi ringan dari titik yang sama. Rumput
  tanah dipisah dan dilewati di atas 78 m, karena sudah tenggelam di 53 m.
- Tampilan lama tersimpan sebagai Old mist, hanya untuk Swamp test.

| Sudut | Panggilan lama → baru | Segitiga lama → baru |
|---|---:|---:|
| gate | 100 → 223 | 157.014 → 262.354 |
| route | 104 → 164 | 157.089 → 200.145 |
| bog | 104 → 144 | 175.703 → 194.835 |
| water | 105 → 137 | 160.318 → 188.725 |
| camp | 60 → 67 | 145.763 → 149.180 |

Waktu gambar SwiftShader, median 5 pasangan berselang: gate 311 → 356 ms,
water 295 → 331 ms, boardwalk 331 → 361 ms. Ini bukan FPS HP.

Bukti lain: 7.383 benda padat identik dengan versi lama, rute rawa berakhir di
posisi yang sama, fisika map utama identik 5.652 langkah, dua gambar tanah map
utama identik per piksel. deploy, r45, speed, speed terrain, river dan swamp lulus.

Yang masih jauh dari acuan: daun pohon bersegi kasar, rumput berupa rumpun
terpisah, terlalu banyak pohon mati, lumpur belum bergumpal, dan papan kayu
terlalu merah. Pohon mati punya benda padat. Mengurangi jumlahnya mengubah
rintangan, jadi tanyakan pemilik dulu.

## Rawa foto 20261231.5

Pemilik mengirim sembilan acuan dan menilai rawa seperti game 2004. Pengukuran
menunjukkan penyebab utamanya cahaya dan warna, bukan kurangnya benda.

| Ukuran (0–1) | Acuan | .4 dengan tanaman baru | .5 |
|---|---:|---:|---:|
| 1% tergelap | 0,05–0,18 | 0,20–0,23 | 0,10–0,12 |
| Saturasi rata-rata | 0,21–0,46 | 0,12–0,23 | 0,27–0,40 |
| Kontras lokal | 0,079–0,129 | 0,056–0,081 | 0,091–0,108 |

Teknik, semuanya hanya di rawa (`fogFar` di bawah 150):

- **Kurva warna** `PRINT` di akhir setiap shader. Tidak ada lintasan layar tambahan.
- **Bayangan matahari** semua tajuk dan batang digambar sekali ke tekstur 1024²
  searah sinar. Tanah, rumput, air, papan dan jeep hanya membacanya.
- **Pantulan** pohon, langit dan papan 512 × 232, diperbarui tiap dua gambar.
  Hanya pohon dalam 92 m, dengan batang ringan. 4–30 panggilan gambar.
- **Rumput dan alang-alang** dua panggilan gambar, mengikuti jeep, rebah di jejak ban.
- **Bakau** rapat di tepi air dan tajuk daun kecil. Tidak punya benda padat.
- **Papan** kelabu lapuk dengan jalur roda. Hanya gambar, permukaan fisik tetap.
- `wipe`: peta jejak rawa dahulu mulai penuh jejak karena warna latar ikut terpakai.

| Sudut | Panggilan .4 → .5 | Segitiga .4 → .5 | Tambahan pantulan |
|---|---:|---:|---:|
| gate | 223 → 218 | 262.354 → 308.548 | 24 / 41.114 |
| route | 164 → 158 | 200.145 → 235.525 | 24 / 37.140 |
| bog | 144 → 140 | 194.835 → 229.037 | 30 / 50.237 |
| water | 137 → 133 | 188.725 → 220.973 | 24 / 38.731 |

Waktu gambar SwiftShader, median 5: gate 378 → 503, water 333 → 506,
boardwalk 410 → 504 ms. Server ini tidak punya GPU, jadi bukan FPS HP.
Lulus: deploy, r45, speed, speed terrain, river, swamp. Fisika map utama identik
5.652 langkah. 7.383 benda padat dan rute rawa identik dengan .4.

Yang masih kurang dibanding acuan, diurutkan dari pengaruh terbesar:

1. Lumpur dan tanah dekat kamera masih rata dan buram. Perlu gumpalan, genangan
   mengilap dan jejak ban dalam seperti di map utama.
2. Cipratan dan ombak di roda masih tipis. Acuan punya semburan putih dan buih.
3. Pohon masih bulat dan seragam. Perlu bentuk melebar, akar bakau dan variasi.
4. Tepi petak rumput dekat kamera masih terlihat. Alang-alang terlalu seragam.
5. Papan kurang celah, retak, pagar dan tiang penyangga di bawahnya.
6. Hutan jauh dan bukit berkabut masih sederhana.
7. Jeep gelap di sisi teduh dan kurang memantulkan langit.

## Rumput tetap 20261231.6

Sebab: kartu rumput dipindah mengikuti jeep dan tumbuh dari tinggi nol, dan
semua rumput bergoyang serempak. Tanah tanpa tanaman berubah 0% piksel.

- Rumput lebar dan alang-alang ditanam sekali di seluruh rawa, sekitar 11.000
  kartu dalam 9 petak, hanya di tempat yang berumput. Tidak pernah muncul atau hilang.
- Rumput halus tetap mengikuti jeep, tetapi larut lewat tepinya pada 8–20 m,
  tertutup rumput tetap. Tiap rumpun punya jarak larut sendiri.
- Goyangan rumput pendek kecil dan tidak serempak. Alang-alang tetap bergoyang.
- Batas luar daun ditambah 3,4 m. Dahulu pohon di pinggir layar hilang terlalu cepat.
- Warna piksel tembus pandang digelapkan. Garis terang di tepi rumput hilang.

| Piksel berubah | meadow | gate | board | sun |
|---|---:|---:|---:|---:|
| Pusat rumput maju 4 m, .5 → .6 | 0,22 → 0,08% | 0,96 → 0,32% | 0,49 → 0,15% | 0,91 → 0,55% |
| Goyangan 0,8 detik, .5 → .6 | 3,44 → 0,94% | 2,63 → 1,09% | 5,00 → 3,37% | 3,27 → 1,82% |

Waktu gambar SwiftShader bergantian dengan .5: gate 448 → 486, meadow 409 → 420,
board 424 → 437 ms (3–8%). Bukan FPS HP. Fisika map utama identik 5.652 langkah.
deploy, r45, speed, speed terrain, river dan swamp lulus.

### Audit fotorealistik

| Bagian | Kenapa terlihat palsu | Cara termurah | Beban |
|---|---|---|---|
| Kayu | Digambar dengan kode: garis sejajar, warna rata, tepi lurus | Foto papan lapuk CC0, relief dipanggang ke warna, ujung patah, celah gelap | Hampir nol, tekstur diganti |
| Tanah | Satu tekstur diregang 5 m, tanpa relief dekat | Foto lumpur CC0 dua skala, basah mengilap dari tinggi tekstur | Kecil |
| Lumpur | Rawa tidak memakai sistem jejak map utama | Pakai `ownT` dan petak detail map utama di rawa | Sedang, paling terlihat |
| Daun | Bentuk daun digambar, warna rata | Foto ranting CC0 di tekstur `plants` yang sama | Nol, tekstur diganti |
| Rumput | Kartu tegak dari satu foto rumpun | Beberapa foto rumpun, normal ke atas, bilah kering | Nol |
| Air | Cipratan tipis, tepi air terlalu bersih | Buih dan garis basah di tepi, semburan roda | Kecil |

Urutan: kayu dan tanah, lumpur, daun dan rumput, air dan cipratan. Setiap aset
dibuat sebagai pustaka bersama untuk kedua map. Poly Haven terjangkau dari server
dan punya beberapa foto papan lapuk dan lumpur (CC0). Sumber foto ranting belum dicari.

## Cahaya jeep 20261231.7

- Sisi jeep yang membelakangi matahari hampir hitam. Sekarang tanah yang terkena
  matahari memantulkan cahaya hangat ke sisi teduh, dan bagian bawah tetap gelap.
- Bayangan pohon dahulu meredupkan seluruh jeep sekaligus. Sekarang tiap titik
  jeep membaca `shadeRT`, jadi bintik cahaya bergerak di badannya.
- Pantulan air dahulu diperbarui tiap dua gambar dan berkedip saat melaju.
  Sekarang tiap gambar pada 400 × 180. Riak mengecil dengan jarak, kilau lebih lembut.
- Ganggang di air dahulu membesar dan mengecil. Sekarang diam. Goyangan daun dan alang-alang dikurangi.
- Garis putus-putus di atas pohon berasal dari tepi tekstur yang bocor. Hilang.

Kamera diam, piksel yang melonjak antar gambar, .6 → .7: board 0,23 → 0,13%,
water 0,31 → 0,16%, sun 0,17 → 0,09%. Waktu gambar SwiftShader bergantian:
gate 457 → 472, meadow 500 → 494, board 445 → 491 ms. Bukan FPS HP.
Fisika identik 5.652 langkah. deploy, r45, speed, terrain, river dan swamp lulus.

## Jeep baru 20261231.8

- 4x4 klasik beratap baja menggantikan jeep terbuka. Posisi roda, ukuran ban dan fisika tetap.
- Sekitar 40.800 segitiga (dahulu 71.160) dan 3,6 MB (dahulu 3,8). Satu panggilan gambar tambahan untuk ban serep.
- Trik termurah: tepi membulat, celah pintu, baut dan tulisan ban ada di normal map.
  Karat, lumpur, kulit dan kayu dari foto Poly Haven (CC0). Bayangan celah dari occlusion map.
- Kaca satu lapis dengan debu dan bekas wiper. Lampu tidak lagi menyala rata.
- Terpal, spoiler Falcon, tangga dan awning Rhino disesuaikan. Papan bak Rhino dihapus.

Membuat ulang, sekitar 4 menit, dengan foto 1K `rust_coarse_01`, `brown_mud_03`,
`brown_leather`, `green_metal_rust` dan `weathered_planks` di folder FOTO:

    python tools/jeep2/build.py KERJA
    python tools/jeep2/bake.py KERJA maps
    python -I tools/jeep2/paint.py KERJA FOTO
    python tools/jeep2/bake.py KERJA finish    # hasil: KERJA/jeep.glb

Waktu gambar SwiftShader, .7 → .8: gate 517 → 467, meadow 453 → 429, board 500 → 512 ms.
Selisih sekecil itu termasuk derau. Bukan FPS HP. Semua tes HANDOFF bagian 6 lulus.

Masih kurang: pantulan langit di cat sisi teduh, lampu depan tanpa kedalaman kaca,
lumpur belum menebal saat menyetir, dan suspensi belum ikut roda.

## Air berkedip 20261231.9

- Rumput dekat kamera ikut digambar di pantulan sebagai lembaran besar. Saat kamera
  bergerak lembaran itu menyapu air, sehingga air berubah dari langit ke cokelat.
  Rumput sekarang tidak ada di pantulan.
- Pantulan memakai penghalus tepi 4x bila GPU mendukung, dan dibaca tiga kali secara
  tegak supaya memanjang lembut. Sedikit warna langit menjaga air teduh tetap terbaca.
- Petak air 20 x 20 piksel yang melonjak saat melaju: board 4,71 → 2,33%,
  open 1,00 → 0,83%. Saat kamera berputar hampir sama (22,9 → 24,1% dan 26,1 → 25,6%)
  karena pemandangannya memang bergeser.
- Waktu gambar SwiftShader .8 → .9: gate 483 → 486, meadow 481 → 455, board 475 → 463 ms.
  Bukan FPS HP. Fisika identik dan semua tes HANDOFF bagian 6 lulus.

## Percikan 20261231.10

- Sebab lumpur muncul di tempat kering: di rawa `mudMask` minimal 0,34 di semua tempat,
  termasuk papan. Sekarang gambar memakai `mire` (lumpur yang benar-benar basah). Fisika
  tetap memakai `mudMask`. Uji di papan, 46 langkah: 828 butir lumpur menjadi 0.
- Lumpur menempel di ban (`carried`), lepas menurut putaran tapak, dan habis perlahan
  setelah keluar dari kubangan. Ban basah menetes (`soaked`). Ban selip melempar lumpur.
- Bentuk cairan dari `tex/splash.jpg` (80 KB): 4 jenis x 4 saat, dibuat `tools/splash.py`.
  Merah = tebal, hijau dan biru = kemiringan permukaan, supaya kena cahaya matahari.
- Air rawa memakai gelombang roda dan jejak perahu seperti sungai map utama.
- Waktu gambar SwiftShader .9 → .10: lumpur 455 → 491, selip 467 → 482, papan 500 → 446,
  kubangan 488 → 489, sungai 688 → 681 ms. Variasi alat ukur sekitar 10%. Bukan FPS HP.
- .11: roda yang masuk atau jatuh ke air dan lumpur melempar mahkota sekali
  (`plunge`), sesuai kecepatan dan jatuhnya. Disertai suara, noda di layar dan getaran
  8–34 ms bila HP mendukung. Butir besar yang jatuh ke air memercik lagi. Waktu gambar
  .10 → .11 saat masuk sungai: 645 → 665, 689 → 664, 692 → 698 ms.

## Cairan 3D 20261231.12

- `waves`: simulasi gelombang 192 x 192 di petak 24 m yang ikut jeep. Merah tinggi,
  hijau kecepatan, biru buih. Roda mendorong, butiran jatuh membuat riak. Kedua air
  membaca kemiringan dan buihnya lewat `stirred`. Berhenti 7 detik setelah tenang.
- `veil`: lembaran air 3D dari tiap roda. Tiap baris titik terbang menurut lintasannya
  sendiri di GPU, lalu robek menurut umur. Jenis lumpurnya memakai panggilan yang sama.
- `lumps`: gumpalan padat (paling banyak 170) dengan bayangan. `marks`: bekas lumpur
  8–14 detik dan bekas basah 3–6 detik di tanah atau papan.
- Tepi air mengikuti derau (`shore`), bukan garis lurus.
- Kedip: bagian di bawah permukaan dipotong dari pantulan (bidang dekat miring), dan
  kilau matahari jauh dilembutkan. Petak yang melonjak saat melaju: board 2,33 → 1,67%,
  open 0,83 → 0,64%. Saat kamera berputar tidak membaik (24,2 → 22,9% dan 25,6 → 27,5%).
- Waktu gambar SwiftShader .11 → .12, median enam gambar: sungai 755 → 726,
  lumpur 517 → 495, kubangan 507 → 518 ms. Bukan FPS HP. Fisika identik.

## Tepi air 20261231.13

- Sebab garis lurus di sungai: lembaran air selebar 21 m berakhir di atas jalan yang
  30–49 cm lebih rendah dari permukaan air. `runOut` melandaikan air sampai menyentuh
  tanah dengan garis berkelok. `under` di shader tanah FORD memakai batas yang sama.
  Fisika (`waterAt`) tidak berubah. Percikan memakai batas yang terlihat.
- Tanah basah: gelap dan mengilap di garis air, mengering ke atas, di kedua map.
  Gelombang roda ikut menggeser garis air. Air sungai yang dangkal lebih bening.
- Percikan: `pulse` memberi tiap roda denyut sendiri. Arah lembaran ikut setir, sisi luar
  tikungan lebih besar, rem mendorong air ke depan, roda selip menyembur ke belakang.
  Ban depan lebih rendah dan lebar, dengan air yang menggunung di depannya.
- Pantulan rawa jangan dipudarkan di air dangkal: kedip naik (1,67 → 2,28%). Dengan cara
  lama 1,61%, dan 0,74% di lokasi open (.12: 0,64%).
- Waktu gambar SwiftShader .12 → .13, median 18 gambar: sungai +1,1%, tepi sungai +2,9%,
  tepi rawa +1,3%. Bukan FPS HP. Fisika identik 5.652 langkah.

## Rawa terbuka (rencana)

Permintaan pemilik, 31 Desember. Belum dikerjakan.

- Kritik: map terlalu terikat rute. Pemain tidak bisa mencoba jalan sendiri. Di luar
  rute jeep kadang tidak bisa keluar tanpa derek atau mulai ulang.
- Acuan: tiga gambar padang rawa. Daratan luas dan rata, rumput emas setinggi roda,
  tanah lumpur terbuka dengan genangan tipis, ranting berserakan, pohon berkelompok,
  pohon mati, palem kecil, garis hutan jauh. Air hanya di cekungan dan alur.
- Aturan: setiap tepi air dan kubangan punya sisi landai. Dari titik mana pun jeep
  standar bisa keluar sendiri dengan maju, mundur atau memilih jalur lain.
  Uji otomatis: taruh jeep di petak acak seluruh map dan pastikan bisa keluar.
- Tujuan misi tetap, tetapi jalurnya bebas. Pilihan nyata: memutar lewat tanah kering
  atau memotong lewat lumpur. Pertahankan simpanan lama dan misi yang ada.

## Contoh 20 meter (lab)

`lab/index.html` berdiri sendiri. Tombol Look menukar NEW dan OLD di tempat yang sama.
OLD adalah tiruan cara gambar rawa sekarang, bukan salinan persisnya. Aset dibuat oleh
`tools/lab` (fetch.py, cook.py, pack.py) dari Poly Haven (CC0). Folder sekitar 17 MB.

- **Tanah dilukis sekali** saat memuat dari lima foto (ubin diputar acak, tidak berulang):
  3072 x 1536 untuk 31 x 15,5 m (sekitar 99 titik per meter), 1536 untuk 48 m.
- **Cahaya dihitung sekali**: 80 arah langit dan 14 arah matahari melewati semua daun dan
  batu. Hasil: `skyRT`, `dirRT` (arah cahaya teduh, tanpa ini tanah teduh tampak datar),
  `sunRT`, dan `volRT` (cahaya per ketinggian untuk tanaman, batu, jeep).
- **Hidup di atasnya**: jejak ban, riak, cipratan, bayangan jeep, rumput rebah, angin.
- Pekerjaan awal dipecah kecil (`flush`) supaya GPU HP tidak menyerah.
- Warna: saturasi 0,47-0,53 turun ke 0,33-0,35 (acuan 0,21-0,46), 1% tergelap 0,02-0,03
  naik ke 0,07-0,08 (acuan 0,05-0,18).
- Waktu per gambar tanpa GPU: NEW 599 ms, OLD 356 ms. Tanah 136, daun 162, batu dan kayu
  54, latar 4. Bukan angka HP. Kalau HP berat, daun dikurangi lebih dulu.
- `textureGrad` di tanah dan batu membuat gambar 956 ms. Pakai `texture2D` atau `textureLod`.
- Kurang: tepi pandang (lebih dari 14 m) memakai foto datar, jadi open world perlu cincin
  jauh yang lain. Mengubah benda besar berarti menghitung ulang cahaya di sekitarnya.
