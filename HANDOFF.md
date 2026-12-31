# Handoff Red Summit

Terakhir diperbarui: 31 Desember 2026.

## 1. Apa ini
Game off-road 4x4 3D di browser: angkut muatan lewat hutan, rawa, ngarai, sampai puncak. Dimainkan di HP Android (layar mendatar) dan komputer.
- Main: https://procontentagency1.github.io/Red-Summit/
- Teknologi: three.js 0.170.0 dan Rapier 0.14.0 dari jsDelivr. Model dibuat dengan Blender. Tidak ada build: file disajikan apa adanya.

## 2. Susunan repo
- `index.html`: SELURUH kode game (sekitar 4.800 baris, satu modul). Ini sumber aslinya.
- `tex/`, `snd/`, `*.glb`, `sky.hdr`: aset.
- `sw.js`, `manifest.webmanifest`, ikon: supaya bisa dipasang sebagai aplikasi.
- `tools/`: alat tes dan skrip pembuat aset. Bukan bagian game. Lihat `tools/README.md`.
- `IDEAS.md`: rencana bertahap yang sudah disetujui.

## 3. Kondisi sekarang
**Contoh 20 meter di `lab/` (halaman terpisah, game tetap .13).** Sudah dicoba pemilik di HP.
Baca [contoh foto](IDEAS.md#contoh-20-meter-lab). Alamat: https://procontentagency1.github.io/Red-Summit/lab/

- Pemilik: ketajaman tekstur sangat bagus, warna awal terlalu menyala. Warna sudah
  disetel ke acuan (`PRINT` di `lab/index.html`).
- Pemilik di HP (31 Desember): sangat lancar, jauh lebih lancar dan jauh lebih realistis
  dari sebelumnya. Ini kesan, angka Speed test belum diterima. Contoh ini kecil dan tanpa
  misi atau ribuan benda padat, jadi kelancaran di peta besar belum terbukti.
- **Jangan memindahkan tekniknya ke `index.html` sebelum pemilik setuju.**

**20261231.13 • Tepi air alami dan percikan ban yang menyibak.** Belum diuji di HP.
Baca [tepi air](IDEAS.md#tepi-air-2026123113). Pembanding `326be5d` (.12).

- Pemilik di HP (.12): air dan lumpur lebih seru dan sedikit lebih natural. Tepi air
  terlalu lurus dan percikan ban depan aneh. Keduanya dikerjakan di .13. Tanyakan hasilnya.
- Nilai percikan dari rangkaian gambar: `node splash_seq.js` di `tools/test`.

- **Arah besar berikutnya dari pemilik:** rawa dirombak menjadi open world yang luas,
  bukan rute sempit. Baca [rawa terbuka](IDEAS.md#rawa-terbuka-rencana) sebelum mulai.

### Riwayat 20261231.9

**20261231.9 • Rawa: air tidak lagi menghilang sekejap.** Belum diuji di HP.
Baca [air berkedip](IDEAS.md#air-berkedip-202612319). Pembanding `8debb95` (.8).

- Laporan pemilik di HP (.8): air hilang atau berkedip kurang dari sedetik saat jeep
  jalan atau kamera digerakkan. Sebab yang ditemukan di server sudah diperbaiki.
  Belum terbukti itu satu-satunya sebab di HP. Tanyakan hasilnya.

### Riwayat 20261231.8

**20261231.8 • Model jeep baru.** Belum diuji di HP.
Baca [jeep baru](IDEAS.md#jeep-baru-202612318). Pembanding `f41ecb4` (.7).

- `jeep.glb` dibuat dari kode di `tools/jeep2` (Blender lewat `pip install bpy`,
  5.3.1, Python 3.13). Ubah di sana lalu buat ulang, jangan mengedit glb.
- Ban serep adalah node `spare` yang memakai mesh dan tekstur roda.
- Tampilan muatan misi di atas rak baru belum diperiksa lewat foto.

### Riwayat 20261231.7

**20261231.7 • Rawa: cahaya jeep dan air tenang.** Belum diuji di HP.
Baca [cahaya jeep dan kedip air](IDEAS.md#cahaya-jeep-202612317). Pembanding `faca8ed` (.6).

- Pencahayaan khusus rawa di `dapple` dan `soil`. Map utama tetap.

### Riwayat 20261231.6

**20261231.6 • Rawa: rumput tidak lagi muncul mendadak dan tanah tidak bernapas.** Belum diuji di HP.
Baca [sebab, bukti dan audit](IDEAS.md#rumput-tetap-202612316). Pembanding `c9c5958` (.5).

- Pemilik di HP: .5 masih relatif lancar, tetapi rumput terus muncul di depan jeep
  dan tanah seperti bernapas. Keduanya dari rumput, bukan dari tanah.
- **Aturan beban dari pemilik:** kejar fotorealistik. Beban boleh naik hanya untuk
  hal yang paling jelas terlihat lebih nyata. Selain itu tidak sepadan. Selalu
  cari cara termurah. Kenaikan sekitar 8% untuk perbaikan ini ia terima.
- **Tujuan akhir:** rawa dan map utama disambung menjadi satu open world. Aset dan
  teknik baru harus bisa dipakai di kedua map. Jangan buat yang khusus rawa saja.
- Pemilik menilai kayu jelek, daun, rumput dan tanah belum seperti foto, dan
  ingin lumpur banyak seperti map utama. Urutan kerja ada di audit IDEAS.md.
- Hasil **Swamp test** dari HP belum diterima.

### Riwayat 20261231.5

**20261231.5 • Rawa: warna, cahaya, pantulan, rumput, bakau dan kayu baru.** Belum diuji di HP.
Baca [hasil dan teknik](IDEAS.md#rawa-foto-202612315). Versi pembanding `c95cfb3` (.4).

- Pemilik menilai .4 sangat jauh dari acuan. Warna sekarang disetel dengan angka:
  `python3 -I tools/test/tone.py gambar...` mencetak titik hitam, kontras dan
  saturasi. Bandingkan dengan tabel acuan di IDEAS.md sebelum menilai hasil.
- Kode ada di `PRINT` (kurva warna rawa), `shadeRT` dan `sunAt_` (bayangan pohon
  dihitung sekali), `SW.mirror` (pantulan 512 × 232), `crown`, `plants`, `planks`
  dan rumput `lawns`. Semua hanya untuk rawa. Fisika dan rintangan identik.
- Lebih berat: di Chromium satu gambar 23–52% lebih lama dari .4. Angka HP
  belum ada. Minta **Swamp test** (60 sesi, As played dibanding tanpa rumput,
  pohon, air atau tanah), lalu Copy results. Jangan menambah beban sebelum itu.
- Yang masih kurang dan urutan berikutnya ada di akhir catatan IDEAS.md itu.
- Tanaman baru memakai `r02`. Jangan mengubah jumlah pemakaian `r01` sebelum
  bagian far forest (`skip` menjaga urutannya), karena rintangan akan bergeser.

### Riwayat 20261231.4

**20261231.4 • Tahap 6 langkah 1 dan 2, Misty Swamp siang cerah.** Belum diuji di HP.
Baca [hasil dan cara tes](IDEAS.md#rawa-cerah-202612314) dan
[acuan visual](IDEAS.md#acuan-visual-tahap-6). Versi pembanding `e5ee1a8`.

- Langit foto berawan, kabut tipis, cahaya hangat, rumput zaitun dan jerami,
  hutan jauh baru, pantulan air 256. Kode ada di `buildSwamp`, `look`,
  `LOOK_OF` dan `setZone`. Map utama tidak berubah.
- Tes HP berikutnya: masuk rawa, menu, **Swamp test** (52 sesi pendek, sekitar
  3–4 menit), Copy results. Clear day dibanding Old mist dalam satu sesi.
  Bagian parts menunjukkan beban tanaman, air dan tanah.
- Di Chromium satu gambar 9–14% lebih lama dari kabut lama. Tunggu angka HP
  sebelum menambah detail. Jika turun jauh, kurangi pohon jauh dan panggilan
  gambar lebih dulu.
- Urutan berikutnya yang disetujui pemilik: air dan pohon jauh, rumput
  berlapis dekat jeep, lalu lumpur dan cipratan. Uji HP di tiap langkah.
- Pohon rawa memakai satu urutan acak `r01`. Jangan menambah atau mengurangi
  pemakaian `r01` sebelum bagian far forest, karena rintangan akan bergeser.

**20261231.3 • Tahap 5 selesai di HP.** [Hasil Android](IDEAS.md#river-test-hp-202612313)
untuk `eced454`. Crossing Normal 23,4 FPS, 1% low 10,4. Flat regular
menghemat 2,69 ms per gambar (6/6), Skip maps 1,21 ms (6/6), Skip
reflections 0,41 ms (5/6). Ketiganya sengaja mengubah gambar selama tes.
Tidak ada kenaikan FPS yang sudah diterapkan saat bermain biasa.

- Usulan berikutnya adalah membuat contoh penyeberangan awal dengan
  interaksi air lebih alami sambil mengoptimalkan tanah biasa berdasarkan
  jarak. Uji setiap perubahan terpisah sebelum menggabungkan. Pemilik
  belum menyetujui perubahan strategi. Pertahankan resolusi dan jejak.
- Chromium dengan muatan, seluruh 24 penyeberangan menempuh 13,26 m
  dengan 60 cetakan. Uji urutan terbalik, pembatalan, pemulihan simpanan,
  muatan, material dan salin hasil lulus. Dua acuan lama dan versi baru
  identik dalam 5.652 langkah fisika, selisih posisi maksimum 0 m.
- Perhitungan shader tanah biasa sama dengan versi .2 setelah makro
  diagnostik dinonaktifkan. Hasil ini tidak mengukur FPS Android.

Tes pemuatan aset, Speed test, Terrain test, ujung alur, rute hutan
dua arah, penyeberangan pelan dan [kontrol gambar POM 0 dan 1](IDEAS.md#kontrol-visual-tahap-5) lulus.

### Riwayat tahap 4

**20261231.2 • Tahap 4 selesai di HP.** [Hasil Android](IDEAS.md#river-test-hp-202612312)
untuk `cb170cc`. Crossing Normal 23,1 FPS. Skip colour menghemat 1,48 ms
(6/6 menang), Skip normals 0,27 ms (4/6). Keduanya hanya untuk diagnosis.
Belum ada optimasi baru saat berkendara biasa.

- Selanjutnya ukur lapisan lokal FORD dan pencahayaan tanah basah secara
  terpisah sebelum membuat cache besar. Pertahankan detail, air, jejak dan
  resolusi saat bermain. Sesi .1 berlangsung sambil mengisi daya dan
  melakukan panggilan. Jangan tafsirkan kenaikan antarversi sebagai efek kode.
- Tes Chromium dengan muatan mencapai 13,26 m dan 60 cetakan di semua
  18 penyeberangan. Pembatalan tes dan pemulihan posisi, muatan, simpanan
  serta material lulus. Dua acuan dan versi baru identik pada 5.652
  langkah fisika, selisih posisi maksimum 0 m.

Speed test, Terrain test, pemuatan aset, logika ujung alur dan kontrol
gambar POM 0 serta 1 lulus. Hutan dua arah dan penyeberangan pelan bebas
hambatan. Lihat [angka gambar](IDEAS.md#kontrol-visual-tahap-4).

### Riwayat tahap 3

**20261231.1 • Tahap 3 selesai di HP. Hentikan Slope split.**
[Hasil Android](IDEAS.md#river-test-hp-202612311) untuk `8cf1ee0`.
Saat menyeberang, median −0,5% (2/6 menang), 1% low turun dari 8,9
ke 7,7 FPS. Belum ada manfaat terukur. Tidak perlu mengulang kandidat ini.
Permainan biasa tetap memakai material asli. Flat ford hanya kontrol polos.

- Tahap 4 mengukur biaya pencampuran warna dan normal tanah luar FORD
  secara terpisah, dengan geometri dan urutan gambar asli. Uji di River
  test saja. Jangan langsung membuat cache atau menurunkan resolusi.
- Tes Chromium dengan muatan menghasilkan 13,26 m dan 60 cetakan pada
  masing-masing dari 18 penyeberangan. Pembatalan, pemulihan, salin hasil,
  Speed test, Terrain test, pemuatan aset dan tes ujung alur lulus. Rute
  hutan dua arah dan penyeberangan pelan bebas hambatan. Dua acuan dan versi
  baru identik pada 5.652 langkah fisika, selisih posisi maksimum 0 m.
- [Perbandingan ketat gambar](IDEAS.md#kontrol-visual-tahap-3) gagal.
  Sebanyak 1–4 piksel per gambar melewati batas 8/255. Segitiga tetap,
  panggilan gambar bertambah empat. Jangan aktifkan untuk bermain sebelum
  hasil HP dan pemeriksaan lanjutan. Pita tepi sungai belum diubah.

### Riwayat pengukuran sebelumnya
**31 Desember • Investigasi saja, game tetap 20261230.5.** [Pita di bawah tangga](IDEAS.md#pemeriksaan-pita-tepi-sungai) muncul saat tanah dasar menutupi sebagian petak detail. Tidak ada lubang di area uji. Perubahan warna paling jelas saat pusat detail bergeser di sumbu Z. Dampak FPS belum diukur. Lanjutkan dengan percobaan sambungan terpisah dan hasil River test .5 dari HP.

[Rencana game sirkuit Android](IDEAS.md#rencana-game-sirkuit-android) disimpan untuk proyek terpisah. Fokus aktif tetap Red Summit.

**20261230.5 • Tahap 2 pengukuran tanah luar.** Acuan .4 di `de3837f`.
Versi ini mengubah River test saja. Belum ada hasil Android .5.

- Dari menu saat menyetir jalankan River test dengan Rusty, Sharp, POM 0,
  Ford HD aktif, tanpa muatan dan 1100 × 494 seperti sesi .4 jika tersedia.
  Biarkan 24 sesi berjalan otomatis lalu tekan Copy results. Untuk menghemat
  token, empat baris perbandingan beserta versi dan pengaturan cukup untuk
  menentukan arah awal. Simpan laporan lengkap untuk analisis sendatan.
- Flat ford dan Flat regular memoloskan kelompok tanah luar bergantian.
  Petak dekat jeep, air dan fisika tetap asli. Lihat
  [metode dan keputusan berikutnya](IDEAS.md#kelompok-tanah-luar-202612305).
  Tunggu hasil HP sebelum memilih material untuk prototipe. Pemilik
  meminta tahap demi tahap. Belum ada optimasi grafis baru di gameplay.
- Pengujian Chromium lulus untuk deploy, r45, Speed test, Terrain test,
  River test dan [gambar tiga titik](IDEAS.md#kontrol-visual-tahap-2).
  Logika jejak ban lulus. Hutan dua arah dan penyeberangan pelan bebas
  hambatan. Fisika .4 lawan .4 dan .4 lawan .5 identik pada 5.652
  langkah, selisih posisi maksimum 0 m. Pada 18 penyeberangan otomatis
  dengan muatan, tiap putaran mencapai 13,26 m dan 60 cetakan. Waktu
  simulasi buatan tidak dapat dipakai untuk menyimpulkan FPS Android.

### Riwayat 20261230.4

**20261230.4 • Tahap 1 pengukuran tanah luar.** Versi pembanding .3
ada di `875a85c`. Pengukuran Android tahap 1 selesai. Pemilik meminta
satu tahap per giliran. Belum ada perubahan material saat bermain.

- [Hasil HP .4 dan usulan tahap 2](IDEAS.md#river-test-hp-202612304)
  sudah dicatat. Tidak perlu mengulang tes yang sama. Crossing Normal
  22,8 FPS, Flat patch 26,3 dan Flat outer 31,4. Median waktu tampilan
  yang dihemat masing-masing 5,38 dan 11,96 ms per gambar, keduanya 6/6.
- Prioritaskan tanah luar. Pisahkan biaya kelompok groundFordMat dan
  groundMat sebelum memilih material yang akan dihitung di muka.
  Pertahankan petak dekat asli.
- Normal memakai tampilan biasa. Flat patch hanya memoloskan petak dekat
  10 × 10 m. Flat outer mempertahankan petak dan memoloskan tanah luar.
  Mode diagnostik berakhir saat tes selesai atau dibatalkan. Cached patch
  dan Soft bed ada di riwayat .3. Jangan mengaktifkannya saat bermain.
- [Metode dan keputusan berikutnya](IDEAS.md#uji-tanah-luar-202612304).
  Angka Time saved
  mengukur selisih waktu tampilan per gambar dalam pasangan satu sesi.
  Tetap jaga ketajaman, lumpur, jejak, fisika dan rs-save.
- Chromium lulus deploy.js, r45.js (hutan dua arah dan menyeberang
  pelan), speed.js biasa dan terrain, river.js, river_capture.js serta
  tes logika ground_tips.js. Fisika .3 lawan .3 dan .3 lawan .4 identik
  selama 5.652 langkah, beda posisi maksimum 0 m. Di river.js semua
  18 penyeberangan menghasilkan 60 cetakan dan 13,26 m per putaran.
  Lihat [hasil gambar dan pita di tepi sungai](IDEAS.md#kontrol-gambar-tanah-luar).

### Riwayat 20261230.3

**20261230.3 • Percobaan material dasar di River test.** Acuan kode
`955dd04` (game .2). Perubahan hanya berlaku dalam tes. Pertahankan
resolusi, kedalaman jejak, material normal dan fisika saat bermain.

- Jalankan River test dari menu, idealnya Rusty, Sharp, POM 0, Ford HD
  aktif, tanpa muatan dan 1100 × 494 seperti tes .2. Biarkan jeep bergerak
  sendiri. Salin hasil 26 sesi dengan Copy results. [Hasil Android .3](IDEAS.md#river-test-hp-202612303)
  sudah diterima. Jangan minta ulang sesi ini.
- Crossing Normal 22,8 FPS, Cached patch 23,9 (+4,4% median), Soft bed
  23,4 (+2,9%). Keduanya menang 6/6. Control Flat patch hanya 26,5 FPS.
  Selanjutnya isolasi material tanah di luar petak 10 × 10 m dalam tes
  berimbang. Pertahankan tampilan normal dan verifikasi di HP setelah
  kandidat baru siap.
- Cached patch menggantikan Tiles. Flat patch membuat petak dekat jeep
  polos sesaat, menggantikan Flat ground yang dahulu meliputi seluruh
  tanah. Soft bed tetap sebagai pembanding. Peta baru hanya dibuat dalam
  River test, sekitar 24 MiB. Lihat [implementasi dan keputusan berikutnya](IDEAS.md#petak-sungai-202612303).
- Jangan pasang Cached patch di gameplay. Gambar tepi sungai terlihat
  sedikit lebih lembut. [Perbandingan tiga titik](IDEAS.md#hasil-gambar-petak-sungai-di-chromium)
  menunjukkan perbedaan jauh lebih kecil saat terendam.
- Uji .2 lawan .2 dan .2 lawan .3 identik dalam 5.652 langkah, selisih
  posisi maksimum 0 m. Pada river.js, masing-masing dari 18 penyeberangan
  menghasilkan 60 cetakan dan 13,26 m. Pemulihan save dan muatan lulus.
  Jam tes otomatis buatan. Gunakan FPS HP untuk keputusan performa.
- deploy.js, r45.js, speed.js, speed.js terrain dan ground_tips.js lulus.
  Hutan dua arah dan penyeberangan pelan bebas hambatan. Konsol bersih.
  Kontrol PNG berbeda hingga 2/255. Penghitungan ulang 12 gambar dengan
  ambang RGB tes tanah 8/255 lulus. Pembaruan pemeriksa diuji dengan
  memutar ulang PNG dari Chromium.

### Riwayat 20261230.2

**20261230.2 • Kestabilan lumpur dan jejak.** Kode game `adf9f49` sudah
tayang dan cocok dengan kedua alamat GitHub Pages. Pembanding kode 20261230.1
(`e8cfe6a`). Versi aktif terlihat pada baris FPS. Setelah pull, cocokkan
`rs-version` di index.html dan hasil `git log -1 --oneline` dengan catatan ini.

- Perubahan aktif ada di `groundMat`, `patchGround`, `cull`, `updateRutTips`
  dan `frame`. Posisi grid dan peralihan tinggi sekarang terpisah. Kontak
  roda mengisi celah visual sementara sampai cetakan berikutnya. Tekstur
  lumpur, tapak tajam, kedalaman maksimum alur 20 cm, resolusi dan jadwal
  cetak tiap empat frame dipertahankan. Jangan mengubah setelan roda Rapier
  untuk menangani cacat gambar ini.
- Dalam uji kamera diam, jumlah piksel di atas ambang perubahan turun 50,6%
  pada lumpur dan 94,4% di kamera rendah pada alur. Perubahan di pinggir
  petak belum hilang seluruhnya. Angka tersebut khusus gambar. FPS saat berkendara biasa
  di lumpur pada .2 belum diukur di HP. Lihat [metode dan hasil](IDEAS.md#kestabilan-tanah-202612302).
- Uji melaju 8,24 m menghasilkan 36 cetakan. Dari 40 frame, 9 membuat
  cetakan dan 31 memakai alur sementara hingga keempat titik kontak. Lihat
  [uji sambungan](IDEAS.md#uji-sambungan-jejak-saat-melaju).
- Fisika .1 lawan .1 serta .1 lawan .2 identik pada 5.652 langkah. Selisih
  posisi maksimum 0 m. deploy.js lulus tanpa berkas hilang atau error.
  speed.js, ground_tips.js dan speed.js terrain lulus. r45.js memeriksa
  menu, versi di baris FPS dan tombol Ford. Jeep melewati hutan dua arah
  dan menyeberang pelan tanpa tersangkut. Tidak ada error di konsol.
- river.js lulus, termasuk pemulihan muatan, simpanan dan penyalinan hasil.
  Normal, Tiles dan Soft bed masing-masing menjalani enam penyeberangan.
  Semua mencatat 13,26 m dan 60 cetakan per penyeberangan. Tes memakai jam
  buatan sehingga belum menentukan mode tercepat di HP.
- Pemeriksaan gambar
  memakai skrip eksperimen di Chromium. Pembungkus baru ground_capture.js
  diuji dengan render tiruan dan ground_diff.py dengan gambar asli.
- [Persiapan migrasi ke Godot atau engine lain](IDEAS.md#persiapan-migrasi-ke-godot-atau-engine-lain)
  disetujui sebagai bagian tahap 2. Catat rumus dan batas antarbagian saat
  mengembangkan fitur. Browser tetap utama. Prototipe native belum dibuat.
- Langkah berikutnya ada di [urutan optimasi](IDEAS.md#urutan-optimasi-selanjutnya).
  [River test HP .2](IDEAS.md#river-test-hp-202612302) sudah diterima.
  Crossing 22,5 FPS. Tiles +0,3% (3/6), Soft bed +3,8% (6/6), material
  polos di Control +57,3% (2/2). Lanjutkan langkah 4, isolasi biaya
  material dasar di area sungai. Grid cache, Tiles dan Soft bed tetap
  khusus tes. Jangan meminta ulang laporan yang sama. Ukur kembali
  setelah ada kandidat baru, sertakan Speed test biasa untuk lumpur.

### Riwayat 20261230.1
Versi 20261230.1 menambahkan **River test** di menu saat menyetir. Mode permainan
normal tetap memakai material .7. Resolusi, fisika, alur ban dan air normal tetap.
- Di HP, saat Ford HD aktif, jalankan River test tanpa menyetir. Tunggu 26 sesi
  otomatis (sekitar 1–2 menit tergantung perangkat), lalu Copy results. Tanah
  sesekali polos saat Flat ground. Ini kontrol khusus tes. Tetap kirim hasil bila
  GPU n/a. Ulangi setelah bermain sekitar 10 menit jika memungkinkan.
- Crossing membandingkan Normal dengan Tiles (lewati petak ban kosong) dan Soft bed
  (peralihan dasar sungai mengikuti jalur roda). Enam putaran dengan urutan berbeda.
  Control mengulangi penyeberangan dan River mengukur saat diam. Baca IDEAS.md
  bagian prototipe sungai untuk metode, batas bukti, gambar dan keputusan berikut.
- Tes memakai jam simulasi tetap untuk gerak jeep. FPS di HP berasal dari waktu
  layar nyata dan GPU mengukur render utama bila didukung. Jangan menyamakan
  FPS tes ini dengan FPS menyetir normal. Tunggu bukti Android sebelum mengaktifkan
  kandidat. Speed test dan Terrain test .7 masih tersedia.
- Pemeriksaan fisika terhadap .7 identik di 5.652 langkah. Chromium memuat semua
  berkas tanpa kesalahan. Tambahkan `node river.js` dari tools/test setelah
  menyiapkan _t2 sesuai bagian 6. Angka waktu dalam tes otomatis tersebut buatan.
- deploy.js, r45.js, speed.js dan speed.js terrain lulus, termasuk hutan dua arah
  dan sungai pelan. river.js lulus termasuk pembatalan, pemulihan kendaraan dan muatan, rs-save,
  urutan enam putaran, GPU tidak tersedia, sampel disjoint dan salin hasil.

### Riwayat 20261229.7
Versi 20261229.7 (4ad50c9) telah diuji. Halaman utama dan index.html sama persis dengan hasil uji.
- Saat menyetir buka menu, Terrain test, biarkan sekitar 3–4 menit lalu Copy results.
  Ada 54 sesi pendek. Enam urutan di tiga lokasi membandingkan Full patch shader (A),
  As it is (B, normal .6) dan Grid cache (C, hanya tes). Speed test biasa tetap tersedia.
- Simulasi 5.652 langkah identik dengan .6. deploy.js, r45.js, node speed.js dan
  node speed.js terrain lulus termasuk pemulihan save, muatan, pembatalan dan salin.
  Tes simulasi memakai jam buatan. Lihat IDEAS.md untuk hasil gambar dan timing terpisah.
- Tunggu hasil Terrain test HP sebelum mengaktifkan cache. Hasil tes .6 setelah restart
  hanya dua putaran. Pemilik ingin bukti berulang dan bersedia menguji perubahan besar.

### Riwayat 20261229.6
20261229.6 menambahkan shader khusus untuk petak detail 10 × 10 m di sekitar jeep saat
seluruh petak cukup datar. Shader ini melewati efek tebing dan membatasi perhitungan
bayangan ke dekat badan dan roda. Lereng tetap memakai shader lengkap. Resolusi tetap.
- Speed test membandingkan As it is dengan Full patch shader di Mud idle, River dan
  Crossing. Ground, old way masih menguji metode lama memilih detail tekstur.
- Chromium lulus deploy.js, r45.js, speed.js termasuk pembatalan pada mode pembanding,
  pemulihan muatan dan rs-save. exact.js dan cmp.py identik dengan .5 selama 5.652 langkah.
  Sembilan gambar dibandingkan dan 2.935 titik diperiksa. Hasil waktu server beragam.
- Hasil HP .6 sudah dicatat pada bagian uji berulang di IDEAS.md.

### Riwayat 20261229.5
20261229.5 mengirim bagian tanah 20 m yang masih mungkin terlihat di setiap petak 40 m.
Lihat indexVariants, terrainMask, cull dan catatan pengukuran di akhir IDEAS.md.
- Sembilan sudut 1100 × 442 mengirim total 21,3% lebih sedikit segitiga tanah dengan jumlah
  panggilan sama. Ada 125 piksel berbeda dari 4.375.800, maksimum 4/255 per kanal. Uji
  siluet tambahan 192 kamera lulus. Resolusi, detail, air, jejak dan simpanan tidak diubah.
- deploy.js, r45.js dan exact.js lulus. Posisi dan kecepatan sama persis selama 5.652 langkah
  dibanding 20261229.4. Belum diukur di Android. CPU pemilahan bertambah sedikit sementara
  waktu render lapisan tanah di SwiftShader turun sekitar 6–7% dalam sampel kecil.

### Riwayat 20261229.4
20261229.4 (a7e062b) tayang dan cocok persis di halaman utama serta index.html.
Melanjutkan 20261228.8 tanpa mengubah resolusi, setelan jeep atau shader air.
- 9041581 mengelompokkan pohon ke enam kelompok menurut jenis dan jarak. 4060b6e memperbarui
  bentuk tajuk, warna, rumput berbiji dan respons rumput terhadap alur ban. 88794fa memberi
  tiga jembatan tekstur lantai aus, baut, penyangga dan pagar. Permukaan fisik jembatan tetap.
- Patok pendek menggantikan bendera kotak. Papan arah baru di simpang dan desa. Penanda ini
  sekarang bisa ditembus agar tidak menyangkutkan jeep. Jumlah collider saat mulai turun
  dari 7.111 ke 6.768. Tiang winch kuning dan gerbang tetap solid. Uji exact.js 5.652 langkah
  menghasilkan angka posisi dan kecepatan yang identik dengan .8 di rute uji. Menabrak lokasi
  tiang lama dengan sengaja tentu berbeda.
- deploy.js, r45.js dan speed.js simulasi lulus termasuk simpanan, salin, rute dua arah dan
  penyeberangan pelan. Tes deploy pertama kehabisan memori saat banyak browser berjalan.
  Pengulangan lulus. Foto dibandingkan pada 1100 × 494.
- Belum diuji di HP. Bandingkan pada resolusi dan setelan sama, terutama River dan Crossing,
  1% low, sendatan, waktu Draw dan Physics. Jangan menyimpulkan FPS dari jumlah draw call.

### Riwayat 20261228.8
Versi 20261228.8 sudah tayang di GitHub Pages. Halaman utama dan index.html cocok persis dengan berkas uji.
Commit f932e35 untuk air dan 79a53b0 untuk dasar sungai serta tes saat menyeberang.
- Chromium lulus deploy.js dan r45.js termasuk hutan dua arah, sungai pelan dan tombol versi FPS.
  exact.js dan cmp.py sama selama 5.652 langkah terhadap .6, selisih posisi 0 m. Speed test simulasi
  termasuk pembatalan, pemulihan simpanan dan salin hasil lulus dengan empat skenario Crossing.
- Riak lebih lebar dan tidak serempak. Percikan, gelombang dan buih merespons roda secara terpisah.
  Perhitungan arus enam batu dilakukan sekali. Di air dalam sebagian perhitungan tanah dilewati.
  Aturan resolusi, fisika, kendali jeep, sistem lumpur dan format rs-save tetap.
- Tes HP berikutnya memakai Show FPS untuk cek versi, lalu Speed test di Android 1100×494, Sharp,
  Rusty, POM 0, Ford HD aktif dan tanpa kargo. Crossing kini juga diuji tanpa tanah serta tanpa air.
  Bandingkan dengan .5 pada resolusi sama. Jangan menyamakan kecepatan gambar di server dengan FPS HP.
- Pemilik menanyakan langkah vegetasi selanjutnya. Rencana di akhir IDEAS.md. Belum ada perubahan tumbuhan.

Versi 20261228.6 menampilkan versi aktif di baris FPS setelah resolusi. Buka ☰ lalu aktifkan Show FPS.
Nomor memakai sumber yang sama dengan Speed test. Tidak ada perubahan gambar dunia, fisika atau simpanan.
Chromium menguji tombol FPS, deploy.js, r45.js serta exact.js dan cmp.py terhadap .5 (5.652 langkah identik).
Tampilan di Android belum diverifikasi.

Tes HP .5 terkonfirmasi pada 1100×494. Sungai 23,0 FPS, menyeberang 21,8 FPS dan 29 sendatan
di atas 50 ms. Tes .3 memakai 1100×442. Jangan menyimpulkan regresi dari dua resolusi berbeda.
Pengukuran baru tersedia di .8. [Hasil dan rencana](IDEAS.md#evaluasi-air-setelah-rilis-tanah).

Versi 20261228.5 sudah tayang (5f3c0cc). Halaman utama dan index.html cocok persis dengan berkas uji.
- Kamera utama melewati petak tanah di luar layar atau tertutup bukit. Satu bagian yang mungkin terlihat
  membuat seluruh petak tetap digambar. Resolusi, detail, jejak, air dan fisika tetap seperti 20261228.4.
- Di sungai, panggilan gambar tanah turun dari 90 ke 78. Uji 192 sudut lulus. Dari sembilan pasang gambar,
  60 piksel berbeda dengan selisih paling besar 2/255 per kanal. Lihat akhir IDEAS.md untuk metode dan batasnya.
- deploy.js, speed.js dan r45.js lulus, termasuk hutan dua arah dan sungai pelan. exact.js dan cmp.py
  terhadap ee83059 identik untuk lama vs lama dan lama vs baru, 5.652 langkah dan selisih posisi 0 m.

Versi 20261228.4 sudah tayang (33c9151 dan 6420454). Halaman utama dan index.html cocok dengan berkas lokal. Lihat akhir IDEAS.md.
- Di luar rawa, bagian air yang seluruhnya kering dilewati saat membuat permukaan. Tujuh permukaan air
  berkurang 5.542 segitiga, sekitar 1,1% seluruh adegan di FOREST 664. Belum ada hasil FPS HP untuk perubahan ini.
- Untuk optimasi geometri saja, empat gambar uji 1100×442 dibandingkan dengan indeks asli. 21 piksel berubah, paling jauh 2/255 per kanal.
  Rilis juga memakai warna, pantulan dan riak baru sesuai contoh Chromium di penyeberangan desa.
- Chromium lulus deploy.js, speed.js dan r45.js (tombol, hutan dua arah, sungai pelan). exact.js dan cmp.py
  terhadap 20261228.3, lama vs lama dan lama vs baru identik selama 5.652 langkah, selisih posisi 0 m.
  Tes lengkap dilakukan sebelum integrasi warna. Shader akhir cocok dengan contoh. Uji gabungan di HP masih diperlukan.

Prioritas berikutnya adalah menaikkan FPS sungai dekat desa awal tanpa menurunkan kualitas gambar.
Hasil Android 20261228.5 sudah masuk. Prioritaskan tanah dan petak jejak, lalu sisa beban pemandangan sungai.
Jangan kurangi efek air, batu atau percikan berdasarkan tes ini. Lihat [diagnosis HP](IDEAS.md#diagnosis-hp-202612283).
Setelah performa membaik, lanjutkan interaksi ban, percikan dan tampilan air. Lihat [rencana sungai](IDEAS.md#sungai-dekat-desa-awal).
Usulan visual untuk tahap itu ada di [tiga referensi PS4](IDEAS.md#tiga-referensi-visual-ps4-dari-pemilik). Baru sebagian tampilan air diterapkan.

Versi 20261228.3 khusus diagnosis sungai sudah tayang (72c52b6). Halaman utama dan index.html di GitHub Pages cocok dengan berkas yang diuji.
Tahap 1 utama sudah selesai. Tidak ada perubahan kualitas grafis atau mekanik untuk bermain biasa.
- Saat siap diuji di Android, gunakan Rusty, Sharp, POM 0, 1100×442, tanpa muatan seperti tes sebelumnya.
  Aktifkan "Ford: new look" (bawaan), lalu ☰ → Speed test. Biarkan otomatis sekitar 2½–3 menit dan pilih Copy results.
  Laporan harus menunjukkan Ford HD on untuk mendapat semua 21 kondisi, dua putaran dengan urutan dibalik.
- River diam di FOREST 664. Bandingkan normal dengan tanpa air, tanpa tanah, tanpa keduanya, Basic water
  (matikan efek HD permukaan air saja) dan Without ford stones (batu khusus disembunyikan, tabrakan tetap).
  Pengujian tanpa tanah juga menyembunyikan petak jejak. Membuka tanah atau air dapat mengubah bagian lain yang terlihat.
- Crossing mulai di FOREST 660 dengan kecepatan awal 5 m/s. Without spray drawing hanya menyembunyikan
  gambar dua kelompok percikan (spray dan surge). Pembuatan serta gerak partikel, kabut dan ombak tetap aktif.
  Periksa jarak kedua putaran dan jumlah Spray. Jumlah dapat bervariasi karena acak dan tergantung FPS.
- Tes logika Chromium dengan waktu buatan dan gambar dimatikan menghasilkan 13,3 m tiap putaran,
  6.086 partikel normal dan 6.060 saat tersembunyi (total dua putaran). Jangan gunakan angka waktu tes ini untuk HP.
- HP pemilik, Rusty, Sharp, POM 0, Ford HD aktif, 1100×442, tanpa muatan. FPS normal 20261228.1 → 20261228.3
  pada dua sesi terpisah, lumpur diam 29,7 → 31,8, melaju 31,7 → 34,6, mulai gas 28,9 → 30,9,
  sungai diam 24,2 → 25,1, desa 30,9 → 31,7, ngarai 29,7 → 32,6. Versi .3 menambah tes setelah optimasi .2.
- Menyeberang 23,7 FPS, 1% low 12,0 dan 24 dari 128 gambar >50 ms. Tanpa menggambar percikan 23,9 FPS.
  Sungai diam tanpa tanah 40,1 FPS, tanpa air 27,8. Belum ada pembanding tanpa tanah saat menyeberang.
- Chromium lokal lulus deploy.js, speed.js dan r45.js (hutan dua arah, sungai pelan, tombol FPS dan Ford).
  exact.js dan cmp.py terhadap 20261228.2, 5.652 langkah lama vs lama serta lama vs baru identik, selisih posisi 0 m.

Sudah jalan: tiga jeep, misi antar, bengkel, derek, rawa, desa, hutan, sungai, puncak; tampilan sungai HD (hanya di satu tempat, dekat desa awal);
cipratan air dan lumpur; penghitung fps dan "Speed test" di menu ☰.

Jejak ban (dipasang 27 Desember): di sekitar jeep ada peta jejak tajam (`ownT`, 32×32 m, pola kembang ban), alur sedalam ±20 cm,
jeep tampak ambles ±10 cm di lumpur (hanya tampilan). Alur dalam tidak lagi dimatikan di HP lambat, dan digambar lebih dulu.
Pemilik sangat suka efek ini. Pertahankan kualitas jejak, lumpur dan ketajaman gambar. Rawa belum dapat jejak baru.

Pengukuran terdahulu di jalur lumpur hutan: cara lama menggambar tanah 19–21 fps dan cara baru 28–30 fps.
Di server perbaikan fisika pernah terukur dari 4,8 ke 2,2 ms per langkah.

Hasil HP pemilik, 27 Desember, jeep diam, SEBELUM commit 8f40782:
- Fisika lama 21 fps, baru 34 fps. Tanpa tanah 47 fps, setengah resolusi 55 fps.
- Pohon, rumput dan air hampir tidak berpengaruh di tes itu. Tanah paling berat di antara yang diuji.
- Setelah jejak baru dipasang pemilik merasa lag bertambah.

Tahap 1, versi 20261228.1 (sudah tayang, main a273c23):
- sw.js meminta halaman baru saat navigasi online dan menyimpan satu salinan offline. rs-save tetap di localStorage.
  Saat online lagi atau kembali ke tab, menu awal bisa memuat ulang. Jika sudah bermain, pilih "Update & restart" di menu.
  Saat rilis berikutnya, naikkan angka di meta rs-version di index.html. Perangkat dengan sw.js lama bisa perlu dibuka ulang sekali.
- Di HP mendatar, buka ☰ → Speed test, biarkan sekitar 2 menit di latar depan tanpa mengubah ukuran layar, lalu "Copy results".
  Tes mengunci resolusi yang sedang dipakai. Ada pemanasan, lalu 2 putaran dengan urutan dibalik. Rute di salinan dunia
  fisika dan peta jejak sementara. Timer misi dan permainan berhenti sampai ditutup. Cancel untuk kembali lebih awal.
- Bandingkan "As it is" dengan "Without deep tracks" saat diam, melaju, dan mulai gas di lumpur. Pembanding mematikan
  petak detail, efek ambles, pencetakan dan pembacaan jejak tajam hanya saat tes. Jejak dasar tetap bekerja.
  "Prints" menghitung cetakan tajam, bukan putaran roda. Cek juga jarak tempuh, variasi dua putaran dan resolusi.
- Physics = ms per langkah dan per gambar, Prep = persiapan gambar di luar langkah fisika, Draw = waktu panggilan render
  di prosesor (waktu GPU belum diukur). Hitches menghitung frame >50 dan >100 ms. 1% low dari rata-rata waktu 1% frame terlambat.
  Perpindahan lokasi, pemanasan dan pembuatan salinan dunia tidak masuk angka ini.

Hasil Chromium, versi lokal dibanding a9cc1bf: deploy.js tanpa berkas hilang atau error. exact.js dan cmp.py:
5.652 langkah di ketiga rekaman, old vs old dan old vs new sama-sama first difference at step None, selisih 0 m.
r45.js lulus (hutan dua arah dan sungai pelan tanpa tersangkut). speed.js lulus untuk 15 kondisi × 2 putaran.
Simulasi pembaruan di server lokal dengan cache 600 detik lulus, termasuk pembukaan offline dan rs-save.
Halaman utama, index.html dan sw.js di GitHub Pages cocok dengan salinan lokal setelah push.

Speed test di HP pemilik, 20261228.1, 1100×442 tetap, Rusty, Sharp, POM 0, tanpa muatan, dua putaran:

| Kondisi | FPS normal | FPS tanpa jejak dalam | Selisih waktu per gambar | Jarak normal per putaran | Cetakan total normal |
|---|---:|---:|---:|---:|---:|
| Diam di lumpur | 29,7 | 32,3 | 2,7 ms | 0 m | 0 |
| Melaju | 31,7 | 36,6 | 4,2 ms | 13,3 m | 168 |
| Mulai gas di lumpur | 28,9 | 32,8 | 4,1 ms | 7,1 m | 124 |

- Tanpa jejak dalam, semua baris mencatat nol cetakan tajam. Saat mulai gas, sendatan >50 ms turun dari 12 ke 8,
  tetapi 1% low tetap 15 fps. Selisih waktu dihitung dari FPS rata-rata dan mencakup seluruh paket efek.
- Diam di lumpur tanpa tanah 54,6 fps, tanpa rumput 29,9, tanpa pohon 30,9, tanah cara lama 29,0.
  Menyembunyikan tanah juga menghilangkan petak jejak. Jangan menjumlahkan kedua selisih.
- Fisika saat diam dari 10,00 ke 4,78 ms/langkah, 22,52 ke 9,66 ms/gambar. Sendatan >50 ms dari 37 ke 4.
  Di enam kondisi normal fisika 4,76–5,64 ms/langkah, Prep 0,57–0,86 dan Draw 5,91–10,59 ms/gambar.
- Sungai 24,2 fps (18 dari 131 gambar >50 ms), tanpa air 26,9 (7 dari 146). Desa 30,9, ngarai 29,7.
  Tes tanpa tanah hanya di lumpur. Penyebab sisa beban di sungai belum dipisahkan.

Uji tambahan setelah bagian 6: jalankan node speed.js dari tools/test dengan web/_t2.html yang sama.
Jam disimulasikan dan gambar dimatikan untuk memeriksa rute, cetakan, pembatalan, muatan, salinan hasil dan simpanan.
Jangan pakai angka kecepatannya untuk menilai HP.

Versi 20261228.2 sudah tayang atas izin pemilik (1a77ff4, 3d1ca4f, 1034b42). Halaman utama dan index.html di GitHub Pages cocok persis dengan berkas yang diuji. Gunakan 20261228.1 sebagai acuan tes HP.
Tanah yang tertutup bukit, lapisan yang tak terlihat dan salinan jejak berlebih bisa dilewati. Resolusi tetap.
- Waktu menggambar tanah saja berkurang 16–24% di tiga lokasi di server. Hasil Android sesudah optimasi ada di atas (20261228.3).
- Tujuh pasang gambar 1100×442 dibandingkan. 56 dari 3.403.400 piksel berubah, maksimum 3/255 per kanal.
  Tidak terlihat detail hilang. Semua penutup sambungan tanah tetap ada. Peta jejak lulus uji lintas tepi.
- Bagian 6 dan speed.js lulus. deploy.js tanpa berkas hilang atau error. r45.js lulus dua arah dan sungai pelan.
  exact.js + cmp.py melawan a273c23, 5.652 langkah, old vs old serta old vs new first difference at step None, 0 m.
- Lihat akhir IDEAS.md untuk langkah tes HP, metode uji dan angka per lokasi.
Instruksi terbaru pemilik menggantikan permintaan izin lama. Setelah diuji, langsung push setiap perubahan ke main.
Satu perubahan besar per commit. Laporkan hasil, gambar pembanding dan batas pengujian.
Jangan turunkan resolusi demi fps. Target pemilik di atas PS3. Papan petunjuk perlu ditinjau desain, posisi dan tabrakannya
karena sering menghalangi jalur. Belum disentuh di tahap ini. Pohon, rumput, rumah dan batu masih sederhana. Kompresi tekstur belum dikerjakan.

## 4. Peta kode `index.html`
Cari komentar judul bagian `/* ---------- ... */`. Urutannya:
- `picture`: satu kali gambar, warna dan kabut.
- `the land`, `the mountain road`, `forks`: bentuk tanah dan semua jalur (`FORKS`).
- `one atlas`, `plants built from`, `what stands on the land`, `the forest floor`: tanaman dan benda.
- `the ground`: shader tanah (`groundMat`). `the ford below the village`: sungai HD. `loose stones`, `cliffs`.
- `physics`: dunia Rapier dan benda padat. `water`, `fuel drums`, `the river forest` (jembatan, kincir).
- `the 4x4`, `dust clouds`, `flying water and mud`.
- `picture size follows the phone's speed`: resolusi otomatis. `sound`, `controls`.
- `menu and intro` (termasuk Speed test), `the game` (jeep, misi, simpanan), `dressing the jeep`, `cargo`, `the garage`.
- `the Misty Swamp`, `two lands` (pindah wilayah, derek).
- `loop`: `step()` (fisika 60 kali per detik) dan `frame()` (gambar). `window.sim` di akhir dipakai oleh tes.

## 5. Jebakan yang sudah pernah kena
- Satu modul dengan `await` di tingkat atas: urutan deklarasi penting. Memakai variabel sebelum dideklarasikan membuat game tidak mau jalan.
- Shader tanah varian sungai sudah memakai 16 tekstur: PENUH, itu batas di banyak HP. Menambah satu saja harus menggabungkan yang ada.
- Shader tanah dipakai tiga kali: `groundMat`, `groundFordMat` (varian `FORD`), dan petak halus dekat jeep. Ubah sumbernya, semua ikut.
- Di shader tanah pakai makro `TEX`, jangan `textureGrad` (itu cara lama yang lambat; disisakan hanya untuk Speed test).
- Memindah, menyembunyikan, atau membuang benda padat: set `raysStale=true`, supaya roda memakai daftar terbaru.
- Ada sekitar 7.000 benda padat. Menambahnya menambah berat fisika.
- Rawa berada di x+2000 (`SWX`) dan baru dibangun saat pertama dikunjungi.
- Game menurunkan resolusi sendiri kalau lambat. Di tes, set `window.sim.lock=true`.
- Jangan menaruh komentar `//` di belakang kode pada baris yang sama di dalam `index.html` yang baris-barisnya panjang:
  sisa baris ikut jadi komentar (sudah dua kali terjadi).
- Browser tes di server hanya 1-2 fps. Pakai untuk membandingkan, bukan sebagai angka fps HP.

## 6. Cara menguji
Dari folder repo:

    sh tools/setup.sh                  # salin game ke tools/web dan pasang pustaka; ulangi setiap habis mengubah game
    cd tools && python3 -I test/mk.py  # buat web/_t.html, halaman untuk tes
    cd test
    node deploy.js ../web              # semua file termuat, tidak ada error
    node r45.js                        # menyetir rute hutan tanpa nyangkut, tombol menu

Perlu Playwright dengan Chromium, Node 22, Python 3 dengan Pillow dan numpy.
Setelah mengubah tampilan, LIHAT fotonya (`tools/test/*.png`) dan bandingkan dengan sebelumnya.

Membuktikan fisika tidak berubah (dari folder `tools`, setelah `setup.sh`):

    nb="s=open('web/_t.html').read(); open('web/NAMA.html','w').write(s.replace('R.setAnimationLoop(frame);','',1))"
    python3 -I test/mk.py && python3 -I -c "${nb/NAMA/_t2}"                      # versi baru
    git show HEAD:index.html > web/index.html                                     # versi lama (sebelum perubahanmu)
    python3 -I test/mk.py && python3 -I -c "${nb/NAMA/_o2}"
    cp ../index.html web/index.html                                            # pulihkan berkas baru
    sed -i 's/if(!navigator.serviceWorker?.controller) checkVersion();//' web/_o2.html  # cegah versi lama memuat ulang saat tes
    cd test && PAGE=_o2 OUT=ex_o1.txt node exact.js && PAGE=_o2 OUT=ex_o2.txt node exact.js && PAGE=_t2 OUT=ex_t1.txt node exact.js && python3 -I cmp.py

Hasil yang benar: `old vs old` dan `old vs new` sama-sama `first difference at step None`. Perintah ini perlu bash.

Setelah langkah di atas, masih di `tools/test` dengan `_t2.html`, jalankan juga

    node speed.js
    node speed.js terrain
    node river.js
    node swamp.js

Periksa semua baris PASS, daftar error kosong dan hasil r45.js tanpa tersangkut.
Tes ini menggunakan jam buatan. Ukur FPS dengan menu game di perangkat nyata.
Untuk perubahan material atau alur, lihat juga [tes gambar](tools/README.md#pemeriksaan-tanah).

## 7. Cara memasang
1. Commit ke `main`, lalu push. GitHub Pages terbit sekitar 1 menit kemudian.
2. Cek: `curl -s "https://procontentagency1.github.io/Red-Summit/index.html?$RANDOM" | cmp - index.html`
3. Pemilik juga punya salinan pribadi sebagai artifact di claude.ai. Tanyakan tautannya kalau kamu bisa memperbaruinya;
   kalau tidak bisa, bilang bahwa artifact belum ikut diperbarui.

## 8. Kalau dikerjakan dua agen atau lebih
- Hanya SATU agen yang mengubah `index.html` pada satu waktu. Sepakati siapa lewat pemilik.
- `git pull` sebelum mulai. Commit kecil, push segera setelah diuji.
- Agen lain bisa mengerjakan aset (`tex/`, `tools/`) atau rencana, di file yang berbeda.
- Aman berbarengan baru setelah kode dipecah (tahap 2 di `IDEAS.md`).
