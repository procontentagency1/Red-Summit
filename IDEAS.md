# Rencana dan pelajaran Red Summit

Laporan lama yang rinci: `git show 9e1b36a:IDEAS.md`. Isi terpentingnya diringkas di bawah.

## Tujuan
- Sefotorealistik mungkin di HP Android, lancar, tetap jalan di browser.
- Satu open world tanpa layar loading: rawa dan map utama disambung.
- Menyentuh lingkungan terasa memuaskan: lumpur, air, rumput, suara.
- Beban boleh naik hanya untuk hal yang paling jelas terlihat lebih nyata.
- Setiap teknik baru harus bisa dipakai di kedua map.

## Rencana utama: tanah yang mengingat
**Final, disetujui pemilik 1 Januari 2027. Urutan dikunci.** Ide baru dicatat, urutan hanya berubah kalau hasil tes menunjukkan ada yang salah.
Langkah 0 dikerjakan di `lab/trail.html`, tinggal hasil HP. Peta versi 3 disetujui dan dikunci pemilik. 1-awal dan 1a selesai di server, menunggu HP. Kalau bagian lain berbeda, ikuti yang ini.

Inti: satu ingatan tanah (kedalaman, kebasahan, geseran, jumlah lintasan) dibaca oleh lumpur, air, rumput, roda dan suara. Tanpa NPC dulu.

**Aturan tiap langkah**
- Dikerjakan di salinan halaman rawa, potongan sekitar 150 m. Rawa yang live dan photo lab tidak disentuh. Yang lolos digabung ke rawa.
- Beban diukur sebelum dan sesudah. Patokan server versi 6: hutan 714 ms, danau 638 ms (`cost.js`). Naik hanya kalau HP terbukti masih punya ruang.
- Foto sebelum dan sesudah dari tempat yang sama. Setir identik, kecuali langkah 5.
- Pemilik mencoba di HP dan menjawab "seru" atau "belum". Kalau belum, diperbaiki dulu. Target akhir: 30 fps stabil.

**0. Persiapan dan hemat GPU** (fondasi, rute contoh dan peta selesai di server; menunggu HP)
- Speed test versi terbaru dan tipe HP dari pemilik. Salinan halaman.
- **Fondasi, sebelum rute diubah** ([jebakan](#jebakan-masa-depan-yang-ditemukan-di-kode-1-januari-2027) 1, 3, 4, 5): letak hutan disimpan sebagai data; tinggi air lewat satu fungsi `waterAt`;
  kode baru memakai koordinat petak; pulih rapi saat memori grafis diambil HP.
- Rute contoh 150 m: jelas dibaca, tikungan, pilihan jalur, celah cahaya. Hutan gelap, lumpur dalam, tepi danau. Empat jenis lumpur contoh:
  basah licin, tebal lengket, tanah gembur, genangan keruh.
- Gambar peta rute seluruh rawa untuk dikritik pemilik. Belum dibangun. Versi 3 dikunci: [rancangan dunia](#rancangan-dunia-yang-bisa-diubah).
- Uji hemat GPU: hitungan `mediump` di tempat yang aman, tekstur ASTC.
  Kalau Packed photographs di HP terbukti menolong: padatkan foto saat loading di browser, bandingkan gputex dan Spark ([riset kedua](#riset-kedua-1-januari-2027)).
- Lulus fondasi: semua pohon di tempat yang sama dan setir identik dengan versi 6, foto sama, game kembali normal setelah memori grafis diputus paksa.
- Lulus: peta disetujui, tampilan sama, fps HP sebelum dan sesudah hemat GPU diketahui.

**1. Ingatan tanah dan bahan tanah baru** (empat bagian, masing-masing diuji sendiri)
- Kode jalur lumpur dipecah sambil jalan: bagian yang disentuh dipindah ke berkas sendiri, satu per commit, setir dan foto harus tetap sama.
- 1-awal. Tempat menyimpan ingatan ([jebakan](#jebakan-masa-depan-yang-ditemukan-di-kode-1-januari-2027) 2): per petak di IndexedDB, ada nomor versi, tanpa batas 60.000 potong. `rs-save` tetap terbaca.
- 1a. Peta lumpur kedua yang menjumlah. Alur makin dalam tiap lewat, lumpur terdorong ke pinggir, tersimpan saat ditinggal.
  Pinggir yang terlalu curam longsor sampai kemiringan wajar, berbeda tiap jenis lumpur.
- 1b. Bahan lumpur, tanah gembur dan serasah dari Blender, warna disetel ke foto acuan. Warna tanah memberi tahu bagian yang lunak.
  Warna asli, lekuk dan keterbukaan disimpan terpisah, tanpa cahaya matahari, supaya jam dan cuaca bisa berubah nanti.
- 1c. Cahaya berarah: lumpur basah mengilap ke arah celah terang, kilaunya diredam di kejauhan supaya tidak berkelip. Bayangan lembut roda dan bodi di tanah dan rumput.
- Lulus: alur masih ada setelah halaman ditutup dan dibuka lagi, lewat kelima jelas lebih dalam dari lewat pertama, dan foto jelas lebih dekat ke `tools/lab/photo/target.jpg`.

**2. Air dan efek lumpur**
- Air merembes dan mengalir di bekas ban menurut kemiringan. Cipratan dan gumpalan mengikuti jenis tanah. Daun dan ranting tersapu roda.
- Lumpur di jeep menempel, mengering pucat, luntur di air, menetes.
- Lumpur cair menutup alur pelan, lumpur tebal tidak. Serpihan menempel di roda ([ide MudRunner](#ide-dari-mudrunner-dan-roadcraft)).
- Lulus: empat jenis tanah terlihat berbeda saat dilindas, air tidak berkedip.

**3. Rumput dan semak**
- Rebah di dua jalur ban searah jalan, sebagian bangkit pelan, gundul kalau sering dilewati. Semak rebah, ranting patah.
- Dahan basah menjatuhkan tetes air saat disenggol jeep, memakai percikan yang sudah ada.
- Lulus: jalur yang dilewati terbaca jelas dari kamera, tidak ada tanaman yang muncul mendadak karenanya.

**4. Bahan pohon, semak dan batu baru** (kotak bahan dan guru, nomor 6 di [ide besar](#ide-besar-yang-menunggu-keputusan-pemilik))
- Mulai dari satu pohon. Sekalian mengurangi pop-up.
- Lulus: angka pohon di `fade.js` turun dari versi 6, beban tidak naik.

**5. Roda merasakan tanah** (mengubah rasa menyetir, disetujui untuk salinan saja)
- Masuk alur, menggali saat selip, amblas, keluar dengan maju-mundur. Muatan berat masuk lebih dalam. Ada tombol mati.
- [Sistem objek](#sistem-objek-dan-teka-teki-jalan) kecil dibuat di sini, dengan derek sebagai pemakai pertama.
- Derek dan pasak darurat dipasang lebih dulu, ganjal kayu menyusul. Aturan tiap roda: [ide MudRunner](#ide-dari-mudrunner-dan-roadcraft).
- Lulus: selalu ada jalan keluar (`ESC`), dan pemilik suka. Baru setelah itu masuk ke rawa.

**6. Suara mengikuti tanah.** Kering, becek, lumpur menyedot, ranting patah. Lulus: jenis tanah bisa ditebak dengan mata tertutup.

**7. Rute dan area lumpur di seluruh rawa**
- Dibangun dari `tools/lab/world.json` ([rancangan dunia](#rancangan-dunia-yang-bisa-diubah)), satu rute setiap kali.
- Cabang pendek berlumpur lawan panjang kering. Jalan pintas yang sering dilewati menjadi jalan.
- Disusun dari potongan rute yang sudah terbukti seru, dipakai berulang dengan variasi.
- [Teka-teki jalan](#sistem-objek-dan-teka-teki-jalan), dimulai dari Jembatan Rusak.
- Satu [misi](#misi-dan-gameplay-inti) contoh dulu: Truk Terjebak. Misi lain menyusul setelah yang ini dinilai seru.
- Map dikunci setelah lumpur langkah 1 dan 5 dicoba di HP.
- Lulus: pemilik bisa menemukan jalan di dalam hutan tanpa melihat peta.

**8. Hujan.** Tanah gelap dan mengilap, genangan naik, jalur rendah jadi sulit. Lulus: rute terbaik berubah saat hujan.

**9. Hutan yang bereaksi.** Embusan angin berjalan, daun jatuh, suara hutan sunyi saat jeep mendekat, burung terbang karena klakson, capung, riak ikan.

Cadangan kalau fps kurang: hutan jauh jadi foto, lalu memakai ulang gambar sebelumnya. Menurunkan resolusi tetap pilihan terakhir.

Nanti, setelah semua di atas:
- Kendaraan: satu truk warga yang meninggalkan jejak, lalu truk terjebak dan jeep saingan. Tiga tingkat: titik di peta, model ringan, model bagus (paling banyak 1-2).
  Lalu lintas lebih ramai hanya di desa dan aspal.
- Hewan yang terlihat sekilas (rusa), selalu menghindar, tidak bisa ditabrak. Jejak kaki di lumpur.
- Desa dengan tanda kehidupan: asap, lampu, jemuran, radio. Suara di radio jeep. Warga yang mengingat pertolongan.
- Manusia yang terlihat dekat: paling akhir, keputusan pemilik.

### Catatan teknis dari riset (1 Januari 2027)
- **Jejak sekarang tidak bertambah dalam:** `stampM` memakai `MaxEquation`, dan keempat saluran `trackRT` sudah terpakai. Karena itu perlu peta kedua.
  MudRunner memakai 128x128 per 16 m, 12,5 cm per titik. Untuk jendela 41 m cukup 328x328. Pola tapak tetap dari `trackRT`. Simpan hanya petak yang disentuh.
- **Fisika dan gambar memakai data terpisah,** seperti MudRunner: salinan kasar di prosesor, versi halus di GPU. Jangan membaca balik dari GPU.
- **Jatah 16 tekstur shader tanah penuh.** Peta lumpur dan arah cahaya harus digabung dengan tekstur yang ada.
- **Hemat GPU:** semua shader rawa memakai ketelitian penuh; panduan Arm menyebut `mediump` bisa dua kali lebih cepat. Gambar tetap rawa sekitar 210 MB di GPU
  (hitungan: lebar x tinggi x 4 x 1,33); ASTC 4x4 sekitar 52 MB, 6x6 sekitar 23 MB. Periksa garis warna dan relief. Petak tanah yang dilukis tidak ikut.
  Arm juga menyarankan mengurangi `discard` dan alpha-to-coverage.
- **Jalan yang terbentuk** ada di Death Stranding, dan Sony punya paten tentang pembentukan rute di sana. Baca patennya sebelum game dijual. Ini bukan nasihat hukum.
- Sumber: gamedeveloper.com (Mud and Water of Spintires: MudRunner), Arm "Optimization advice for graphics content on mobile devices",
  SIGGRAPH 2013 (Lighting Technology of The Last of Us, hanya ringkasan), 80.lv dan videogameschronicle.com (paten).

### Rancangan dunia yang bisa diubah
`tools/lab/world.json` adalah satu-satunya sumber: bukit, jalan, jembatan, tempat, rahasia dan misi. `route_map.py` memeriksa lalu menggambarnya.
Yang bertanda `built` ditulis ke `lab/s_world.json` dan dibaca jalur lumpur: satu tanjakan, tiga papan, patok dan kain di rute contoh.
- Papan, patok, kain dan celah cahaya **dihitung dari jalan**. Geser jalannya, penandanya ikut. Jangan menaruhnya dengan tangan.
- `id` tidak pernah diganti nama atau dipakai ulang; simpanan pemain menunjuk ke `id`. Yang dibuang diberi `"off": true`.
- Aturan yang diperiksa: semua jalan tersambung, tanjakan di bawah 34%, paling jauh 100 m tanpa hal baru, tempat dekat jalan, rahasia 25-90 m dari jalan,
  dan tiap misi punya jalan pendek berlumpur serta jalan panjang yang lebih kering.
- **Versi 3, yang dicari mata:** tiap percabangan harus memperlihatkan satu tujuan dalam 170 m, paling sedikit 60% jalan melihat satu tujuan, dari mana pun paling jauh 75 m
  ke tempat atau temuan, dan tiap temuan serta rahasia harus memberi sesuatu (`gift`: barang, pemandangan, jalan pintas). Temuan ada di `finds`, pandangan pilihan di `vistas`.
  Pohon yang menghalangi dipilih sendiri oleh `route_map.py`, sesedikit mungkin. Tinggi dan lebar pohon dihitung dari model, lebar tajuk perkiraan; semak dan kabut belum dihitung.
  Yang tinggi (`tall`, meter) dilihat dari jauh: menara 20, Pohon Raksasa 24, asap gubuk dan truk 24, tangki air 16. Ke mana dua jalan pintas mengarah belum dirancang.
  Membuka pandangan bisa menambah beban gambar: ukur saat dibangun.
- Saat dibangun (langkah 7): acak tiap benda dari `id`-nya sendiri, bukan dari satu deret. Jejak disimpan per petak bersama versi petaknya; kalau bentuk tanah satu petak berubah,
  hanya jejak petak itu yang dihapus. Kalau jeep tersimpan di tempat yang berubah, pindahkan ke jalan terdekat.
- Ukuran HP belum diuji: pemandangan dari bukit menggambar lebih banyak pohon. Uji satu bukit dulu (`h-test`, di rute contoh).
- Navigasi: dunia menunjukkan jalan dulu, lalu penanda kayu, lalu bantuan layar (peta bulat game utama, garis misi, panah saat tersesat) yang bisa dimatikan.

### Sistem objek dan teka-teki jalan
Disetujui pemilik 1 Januari 2027. Belum dikerjakan.
- Tiap benda di data punya `id`, bentuk, letak dan daftar kemampuan. Kemampuan pertama: ditarik derek, diangkut, mengapung, menutup jalan, membuka jalan, diajak bicara.
  Benda baru dengan kemampuan yang sudah ada cukup ditambah di data. Benda yang rusak datanya dilewati dengan peringatan, game tetap jalan.
- Yang disimpan hanya perubahan per `id` (misalnya jembatan sudah diperbaiki), ada nomor versi. `rs-save` tetap terbaca.
- Benda jauh tidur di fisika dan tidak digambar, seperti `wakeSolids`. Ukur beban sebelum dan sesudah.
- NPC tetap belakangan. Yang berdiri dan memberi misi memakai sistem ini; yang berjalan dan bereaksi adalah pekerjaan terpisah.

Teka-teki jalan. Aturan: **paling sedikit dua jawaban, dan selalu ada jalan keluar untuk jeep.**
1. Jembatan Rusak: antar kayu untuk memperbaiki, jalan pendek terbuka seterusnya. Jawaban lain: lewat air atau memutar.
2. Pohon tumbang: ditarik derek, atau memutar.
3. Sungai tanpa patok: bagian dangkal dibaca dari warna dan riak. Jawaban lain: jembatan kayu. Patok otomatis dimatikan di titik ini.
4. Lumpur terlalu dalam: batang kayu sebagai alas, atau memutar.
5. Jalan tersembunyi: bekas ban samar menuju rahasia. Tidak wajib, jadi tidak perlu jawaban kedua.

### Misi dan gameplay inti
Kerangka disetujui pemilik 1 Januari 2027. Belum dikerjakan. Koin, tiga jeep, bengkel, antaran dan penyelamatan truk sudah ada di game utama: dipakai lagi, `rs-save` tetap terbaca.

**Putaran:** ambil muatan, pilih jalan, berjuang, sampai, dunia berubah, tempat baru terbuka.

| # | Misi utama rawa | Yang dipelajari | Dunia berubah |
|---|---|---|---|
| 1 | Antar perbekalan ke Menara Pandang | Menyetir, membaca jalan | Peta terbuka |
| 2 | Selamatkan Truk Terjebak (**contoh pertama**) | Lumpur dalam, derek | Warga mulai memberi pekerjaan |
| 3 | Ambil kayu dari Gubuk | Muatan berat, pilih rute | Bahan jembatan terkumpul |
| 4 | Perbaiki Jembatan Rusak | Semua digabung | Jalan pendek terbuka |
| 5 | Antar barang saat hujan | Rute lama jadi sulit | Wilayah berikutnya terbuka |

Di luar misi utama: pekerjaan bebas, panggilan radio, empat rahasia tanpa penanda layar, tantangan opsional. Puncak adalah tujuan akhir dan terlihat sejak awal.

**Batas:** tidak ada bensin atau kerusakan yang menghukum. Satu misi 3-8 menit. Gagal tidak mengulang dari awal, muatan yang jatuh bisa diambil lagi.

**Pekerjaan berulang dan kemajuan** (ide pemilik, rinciannya usulan, belum disetujui)
- Pekerjaan disusun dari data: asal, tujuan, muatan, keadaan (hujan, malam, jalan tertutup) dan satu kejutan. Tidak boleh sama dengan dua pekerjaan terakhir.
  Variasi terpenting datang dari tanah: alur buatan pemain, jembatan yang sudah berdiri, air yang naik.
- **Membangun:** proyek bertahap yang terlihat berubah (jembatan, gubuk, desa). Tiap tahap meminta muatan tertentu dan memberi kegunaan, bukan hanya hiasan.
- **Memperbaiki:** bangkai kendaraan ditemukan di luar jalan, ditarik pulang, suku cadangnya dicari, lalu menjadi kendaraan yang bisa dipakai.
- **Upgrade:** ban lumpur, derek panjang, snorkel, suspensi, rak. Tiap upgrade membuka cara baru dan punya imbangan. Tidak boleh membuat lumpur tidak berarti.
- **Kustomisasi:** cat, velg, lampu, stiker. Sebagian hanya dari rahasia atau misi, tidak dijual.
- Urutan: satu pekerjaan, satu proyek dan satu upgrade dulu. Diperbanyak hanya kalau pemilik mengulanginya tanpa disuruh.

### Mode tantangan satu jalur (1 Januari 2027, ide disimpan)
Pemilik: disimpan sebagai ide, pengembangan open world diteruskan. Belum ada jadwal. Memakai jalan open world yang sama, bukan peta terpisah.
- Dikejar air bah di rawa, longsor batu di gunung. Jeep pelan dan berat: serunya memilih jalur dan tidak berhenti, bukan kecepatan tinggi.
- Bayangan rekor sendiri (jeep transparan), lebih murah daripada musuh. Alur dari percobaan sebelumnya tetap ada dan mengubah jalur terbaik.
- Rintangan dengan peringatan dan selalu ada celah. Tiga medali, satu jalan pintas berisiko.
- Rute contoh hanya sekitar 30-45 detik: cukup untuk menguji, terlalu pendek untuk jadi mode penuh.
- Waktu yang masuk akal untuk menimbang lagi: setelah langkah 5 (roda merasakan tanah), atau lebih awal kalau pemilik menilai rute contoh "belum seru".

### Riset kedua (1 Januari 2027)
Game terbaru, Rockstar, GitHub dan penelitian. Empat hal masuk ke langkah 0, 1a, 1c dan 3. Belum ada yang diuji.
- **Foto dipadatkan di HP:** gputex (github.com/verekia/gputex, MIT, punya jalur WebGL2) mengubah webp/jpg menjadi ASTC atau ETC2 saat loading, jadi tidak perlu menyimpan
  berkas per format. Pembuatnya menyarankan Spark (ludicon.com/sparkjs) untuk pemakaian serius. Di ASTC, relief dibaca dari `.ra`, bukan `.rg`. Periksa tepi daun dan waktu loading.
- **Kilau di kejauhan (Toksvig):** panjang relief rata-rata di mip menunjukkan kasarnya permukaan; makin pendek, kilau makin lebar dan redup. Tidak perlu tekstur baru.
- **Longsor:** lumpur pindah ke titik tetangga kalau bedanya melewati kemiringan wajar. Cukup di petak yang baru dilindas, lalu berhenti.
- RDR2 (analisis penggemar) dan Ghost of Yotei (PlayStation Blog) juga menyimpan jejak di peta kedalaman. Arah langkah 1 tetap.

Ditunda, hanya kalau datanya mendukung:
- Penghalus tepi 2x: kalau No edge smoothing di HP jauh lebih cepat. Tepi daun bisa lebih kasar.
- Snapdragon GSR 1 (penajam, BSD-3): hanya kalau resolusi terpaksa turun.

Tidak dipakai, jangan diriset ulang tanpa alasan baru: DLSS, Arm NSS dan Qualcomm ANF (butuh GPU baru, tidak ditemukan jalannya dari browser);
frame generation (butuh data gerak tiap piksel, setir terasa telat); Gaussian splatting (cahaya terkunci); visibility buffer (kalah cepat di uji browser pada chip Apple saat rumput padat).

### Ide dari MudRunner dan RoadCraft
Dicatat 1 Januari 2027 dan masuk ke langkah 2, 5 dan 7. Urutan tidak berubah. Belum diuji.
- **Langkah 5, amblas tanpa menggali fisika.** Tanah fisika dibiarkan utuh; tiap roda diturunkan sedalam alurnya lewat panjang suspensi per roda.
  Kalau alur terlalu dalam, perut jeep menyentuh tanah asli dan kandas dengan sendirinya. Risiko: roda menembus tanah, jeep bergetar. Uji ini dulu.
- **Langkah 5, aturan tiap roda** (versi sendiri; rumus MudRunner tidak dipublikasikan, kode dan asetnya tidak disalin):
  1. Makin lunak tanahnya dan makin berat bebannya, makin dalam. 2. Makin dalam, makin berat didorong. 3. Roda selip menggali.
  4. Alur menuntun roda ke samping. 5. Terlalu dalam, perut jeep kandas.
  Hanya aktif di tanah lunak: di tanah kering rasa setir harus identik (`phys.js`). Target: keluar dari lumpur dalam hitungan detik sampai satu menit.
- **Langkah 5, derek harus ikut.** Ulasan SnowRunner: derek membuat terjebak jadi seru; terjebak tanpa tempat mengait itu menyebalkan. Derek sudah ada di game utama,
  belum di rawa. Selalu sediakan jangkar, atau pasak darurat.
- **Langkah 5, ganjal jalan.** Batang atau papan ditaruh di lumpur: kedalaman di petak itu dikurangi dan gambarnya ditambah. Dari RoadCraft: pemain memperbaiki jalan.
- **Langkah 2, lumpur melekat dan menutup.** Serpihan menempel di roda. Lumpur cair perlahan menutup alur, lumpur tebal tidak. Gumpalan jatuh membuat noda di tanah.
- **Langkah 7, potongan siap pakai.** MudRunner menyusun peta dari potongan kecil (jalan, danau, desa) yang dipakai berulang. Buat potongan lumpur yang sudah terbukti seru.
- Di Switch, lumpur, air dan fisika MudRunner tidak dikurangi; yang dikurangi grafisnya. Jadi simulasi lumpur sederhana bukan bagian terberat.
- Hindari: perjalanan lambat tanpa kejadian, dan kehilangan kemajuan besar karena satu kali terjebak.

### Waktu hari dan cuaca (1 Januari 2027, usulan, belum diuji)
Cahaya rawa dihitung di HP saat loading, bukan disimpan di file. Yang terikat matahari hanya `sunT`; keterbukaan tempat (`skyT.a`) tidak berubah menurut jam.
- **Syarat untuk langkah 1 dan 4:** jangan memanggang cahaya matahari ke warna bahan Blender. Simpan terpisah: warna asli, lekuk, keterbukaan. Kalau tidak, game terkunci di satu jam.
- Mendung: kecilkan matahari, pakai langit mendung. Cocok dengan langkah 8.
- Pilih jam sebelum main: hitung `sunT` untuk arah matahari lain.
- Matahari berjalan pelan: hitung `sunT` berikutnya sedikit demi sedikit, lalu campur ke peta yang sama supaya tidak menambah jatah tekstur.
- Malam: lampu jeep sebagai cahaya bergerak, bulan sebagai matahari redup.
- Perlu diubah: arah matahari `S` dan `SUN` sekarang angka tetap di dalam shader; foto langit per suasana; warna kabut.

### Jebakan masa depan yang ditemukan di kode (1 Januari 2027)
Hasil membaca `lab/swamp.js`, belum diperbaiki. Nomor 1-5 disetujui pemilik dan masuk ke langkah 0 dan awal langkah 1. Nomor 6-9 menyusul.
1. **Satu deret acak untuk seluruh dunia** (`rnd`, `rf`). Menambah satu jalan atau pohon menggeser semua pohon sesudahnya, sehingga jejak tersimpan bisa berakhir
   di bawah pohon. Simpan letak hutan sekarang sebagai data (hutan tetap sama), dan benda baru memakai acak per petak.
2. **Ingatan jejak terbatas dan hilang.** Paling banyak 60.000 potong (`segN<60000`) dan 700 per petak, setelah itu jejak baru tidak dicatat. Tidak disimpan saat ditutup.
   Peta lumpur disimpan per petak di IndexedDB, dengan nomor versi format. `localStorage` terlalu kecil. `rs-save` tetap terbaca.
3. **Satu tinggi air untuk seluruh dunia** (sekitar y=0), tersebar di banyak tempat (`height(...)<...`, cermin). Danau gunung, sungai miring dan air di alur tidak mungkin.
   Lewatkan semuanya ke satu fungsi `waterAt(x,z)`; awalnya tetap menjawab tinggi yang sama.
4. **Dunia adalah satu kotak 512 m** (`SIZE` ada di 14 tempat shader). Pegunungan dan desa butuh petak yang dimuat bergantian. Kode baru memakai koordinat petak, jangan `SIZE`.
5. **Tidak ada penanganan saat HP mengambil kembali memori grafis** (`webglcontextlost`), di rawa maupun game utama. Peta yang dilukis bisa hilang setelah pindah aplikasi.
   Simpan kemajuan, lalu muat ulang dengan rapi. Belum pernah diuji di HP.
6. **Setir, gearbox, kamera dan suara ada dua salinan** (game utama dan rawa). Jangan membuat fitur dua kali. Setelah langkah 5, pemilik memilih halaman mana yang jadi dasar.
7. **Tenggelam sekarang cuma gambar** (`sinkNow`, `rutAt`), fisikanya tidak tahu. Ganti saat langkah 5, jangan ditumpuk.
8. **Lisensi.** Repo publik belum punya berkas LICENSE, dan lisensi tiap suara (LaSonothèque, OpenGameArt) belum tercatat per berkas. Bereskan sebelum dijual.
9. **Baru satu HP yang menguji.** Coba minimal satu HP yang lebih lemah sebelum langkah 7.

## Rawa terbuka

`lab/swamp.html` dan `lab/swamp.js`. Prinsipnya: **yang diam dihitung sekali, yang bergerak dihitung tiap gambar.**

| Bagian | Cara kerja | Di kode |
|---|---|---|
| Bentuk tanah | Satu tingkat air (0 m). Semua tepi landai, air paling dalam sekitar 0,6 m | `H`, `MUD`, `GRASS`, `way_` |
| Cahaya | Saat memuat, tiap pohon melempar bayangan fotonya: 8 arah matahari dan 24 arah langit | `sunRT`, `skyRT`, `cast` |
| Lukisan tanah | Lima foto dicampur jadi petak, sedikit di depan jeep. Tiga lembar: 25,6 m, 102,4 m, seluruh peta. Hanya petak yang terlihat, 3-4 per gambar dalam satu kali gambar, lalu muncul perlahan | `paint`, `paintGround`, `tiles_`, `LV`, `ALL` |
| Bentuk yang digambar | Empat jaring bertingkat yang bergeser dalam langkah utuh, supaya tanah tidak "bernapas" | `nets` |
| Air | Digambar oleh shader tanah yang sama, jadi tidak ada permukaan terpisah yang bisa berkedip. Pantulan 560 x 252 | `GF`, `mirRT` |
| Ombak | Persamaan gelombang di jaring 10 cm sekitar jeep, didorong roda, berhenti di tepi | `waves`, `srcs` |
| Jejak ban | Dicap ke peta 41 m, dan disimpan sebagai daftar. Jejak muncul lagi saat kembali (sampai halaman ditutup) | `press_`, `segs`, `trackWindow` |
| Pohon | Dekat (40 m): batang 3D dan foto dahannya. Jauh: satu foto utuh, diurutkan dari yang terdekat | `nearT`, `farMesh`, `sortFar` |
| Rumput dan pakis | Terikat pada tempatnya, rebah di bawah jeep dan tetap rebah | `grassM`, `lawns` |
| Percikan | Lembar air dan butiran. Roda depan membelah ke samping, roda belakang melempar ke belakang | `touch`, `fly` |
| Lumpur di bodi | Menebal di lumpur, luntur di air | `mudU`, `wetU` |
| Latar | Foto hutan photo lab, hanya ke arah yang ada hutannya. Di air terbuka tinggal di balik pohon, atasnya langit | `seeWoods`, `inW`, `woodsP` |
| Yang tidak terlihat | Pohon, rumput dan tanah di belakang kamera tidak digambar | `see`, `seen_` |
| Pantulan | Gambar kedua hanya di air luas. Genangan di hutan memantulkan foto hutan | `mirK`, `mirWant` |
| Resolusi | Turun sampai 80% kalau lambat, naik lagi kalau lancar | `pace`, `size_` |
| Batas peta | Hutan rapat dengan batang padat. Tidak ada dinding tak terlihat | `EDGE`, `belt` |

Angka di komputer server tanpa chip grafis. **Bukan angka HP.**
- Satu gambar sekitar 760 ms. Photo lab 599 ms di komputer yang sama, jadi kira-kira seperempat lebih berat.
  Yang paling berat: tanah (120), pohon dekat (111), pohon jauh (99), pantulan (77), rumput (39).
- 330 sampai 430 ribu segitiga. Memuat sekitar 30 detik (photo lab sekitar 50).
- Warna: saturasi 0,27 sampai 0,49 (acuan 0,21 sampai 0,46), 1% tergelap 0,03 sampai 0,11.
- Tes keluar sendiri: lihat [tools/README.md](tools/README.md#photo-lab-dan-rawa-terbuka). Hasil 24 titik acak: 24 dari 24 lulus.

Jebakan yang sudah kena:
- Rapier menyusun ulang daftar semua benda padat (4.494) tiap langkah. Daftarnya sekarang dibuat sekali: 3,53 jadi 1,00 ms
  per langkah, setir identik di 1.200 langkah. Kalau nanti ada benda padat yang bergerak, daftar itu harus dibuat ulang.
- Matahari, warna dan latar rawa harus sama dengan photo lab. Mengubahnya sendiri-sendiri membuat gambar datar dan pucat.
- Foto pohon jauh berganti menurut arah pandang. Harus melebur, bukan melompat.
- Setiap mengubah `swamp.js`, naikkan `?v=` di `swamp.html` supaya HP tidak memakai salinan lama.
- Tepi daun berhalo putih karena alpha bocor ke halaman. Alpha kanvas diisi penuh di akhir tiap gambar.
- Lumpur basah memantulkan langit lebih terang dari air: tampak seperti aluminium. Kilapnya sekarang dari `skyE`.
- Batas tembus pandang memakai *alpha to coverage*, bukan pola titik.
- Bagian yang disalin dari game ditandai "copied word for word". Kalau game berubah, salin ulang.

## Daftar kritik dan urutan kerja

Belum dikerjakan. Urutan dari yang paling terasa.

**Performa**
1. Tidak ada angka HP. Semua pilihan di bawah menunggu Speed test.
2. Beban gambar per titik belum banyak turun. Yang terberat: tanah, pohon dekat, jeep.
3. Memori tekstur diperkirakan lebih dari 300 MB karena belum dikompresi. HP lama bisa gagal memuat.
   Kompresi (KTX2) memotongnya beberapa kali lipat.
4. Fisika, jejak dan percikan berbagi satu inti prosesor dengan gambar. Fisika bisa pindah ke inti lain.
5. Pohon masih bertumpuk banyak. Bagian peta yang tertutup pohon lain bisa dilewati.

**Interaksi**
1. Jejak ban hanya tampilan. Roda belum merasakan alur yang dibuatnya sendiri.
2. Semak, ranting dan pohon kecil tidak bereaksi. Seharusnya rebah, patah dan bergoyang saat tersenggol.
3. Daun tidak beterbangan, burung dan serangga tidak ada, suara hutan belum ada.
4. Air tidak meninggalkan tepi basah, tidak menetes dari jeep, dan tidak menjadi keruh setelah dilewati.
5. Lumpur tidak menutup kembali perlahan dan tidak menumpuk di ban.

**Fisika**
1. Air hanya memperlambat. Belum ada dorongan arus, daya apung atau gelombang di depan bemper.
2. Lumpur hanya mengurangi cengkeraman secara rata. Belum ada kedalaman: ban menggali, jeep duduk di perutnya, lalu keluar dengan mengayun.
3. Bodi jeep satu kotak. Benturan ke batu dan kayu terasa kaku.
4. Batang tumbang tidak bisa bergeser atau terguling.

Mengubah rasa menyetir perlu izin pemilik. Jeep harus tetap bisa keluar sendiri.

**Tampilan**
1. Bentuk pohon berulang: empat jenis saja.
2. Batang pinus terlalu lurus dan polos.
3. Kabut dan sinar matahari belum berupa berkas cahaya.
4. Sambungan pohon jauh ke dekat pada 40 m masih bisa terlihat saat melaju.
5. Dermaga adalah satu-satunya penanda. Peta perlu tempat yang ingin didatangi.

## Permintaan pemilik: interaksi dan rute (dicatat, belum dikerjakan)

Urutan kerjanya ada di [rencana utama](#rencana-utama-tanah-yang-mengingat).

Syarat dari pemilik: performa tetap sama atau naik. Ukur sebelum dan sesudah tiap langkah.
1. **Lumpur dan tanah adalah inti keseruannya.** Ban menggali, alur makin dalam, jeep merasakan alur dan bisa amblas, lalu keluar dengan maju-mundur.
2. **Area lumpur dan tanah diperbanyak dan diperluas.** Terukur sekarang: lumpur 17% peta dan 44% jalur; yang tebal 7% peta dan 19% jalur.
   Buat beberapa jenis yang terasa beda: basah licin, tebal lengket, tanah gembur, genangan keruh.
3. Rumput dilindas mengikuti jejak ban, semak rebah, ranting patah. Rumput rebah permanen sudah ada, tapi masih kasar.
4. Burung kabur, suara hutan, air menetes dari jeep, air mendorong jeep, batang kayu bergeser.
5. **Rute:** pemilik merasa kurang seru dijelajahi, dan jalur di dalam hutan sulit dibaca. Tantangan boleh, asal menarik dan jelas. Usulkan desain dulu.

Menggali, amblas, arus dan batang bergeser mengubah rasa menyetir: tunggu persetujuan pemilik.

## Acuan cahaya baru

Pemilik setuju ide 1 (matahari rendah, bayangan kebiruan, langit biru berawan) dan ide 2 (cahaya menembus daun, tanah basah berkilau).
Ide 3 (efek lensa) tidak. Acuan kedua dari game lain: hamparan rumput hijau-emas, langit biru, bayangan jelas. Versi 4 mengerjakan bagian luar hutan:
semua perubahan warna dikali `open_` (0 di hutan, 1 di tempat terbuka), jadi hutan tetap seperti Look: NEW. Belum ada: awan tebal yang jelas, bukit jauh.

Pemilik mengirim sembilan gambar pada 31 Desember: jalan tebing, hutan berkabut dengan motor, pesawat di atas
teluk. Gambarnya tidak disalin ke repo. Ciri yang terlihat:
- Matahari rendah di depan atau samping kamera. Tepi daun dan rumput menyala, sisi dekat gelap.
- Bayangan panjang kebiruan, bagian terang hangat, langit dekat matahari hampir putih.
- Kabut menebal menurut jarak dan ke arah matahari, bukan rata.
- Permukaan basah dan aspal berkilau ke arah matahari.
- Warna hijau kusam. Hanya kendaraan yang jenuh.
- Lensa: cahaya melebar di area terang, pinggir gambar buram saat melaju.

## Synth-6K (dicek 31 Desember)
Pemadat tekstur berlisensi MIT, github.com/IanCadle/synth-6k. Untuk memori dan ukuran unduhan, bukan pencahayaan. Butuh WebGPU, sedangkan game memakai WebGL2.
Belum dipakai. Cara serupa yang cocok dengan WebGL2: tekstur KTX2.

## Peta jalan
1. Rawa terbuka lulus di HP, lalu masuk ke game dengan misi dan simpanan lama tetap jalan.
2. Teknik yang sama untuk map utama (jalan gunung dan tebing butuh lukisan tanah dari samping).
3. Kedua wilayah disambung tanpa layar loading.
4. Pecah `index.html` jadi berkas kecil. Perilaku harus sama persis, dibuktikan dengan uji.
5. Wilayah baru: gunung salju, pesisir dan bukit pasir.

Alasan untuk terus bermain: desa tumbuh karena antaran, panggilan radio minta tolong, cuaca dan malam mengubah
rute, peta dibuka sendiri, puncak rahasia. Mode jeep terbuka disetujui sebagai ide untuk bengkel atau jeep baru: **jangan dikerjakan dulu**.

## Pelajaran dari pengukuran di HP

HP pemilik, 1100 x 494, game lama. Berlaku sebagai petunjuk, bukan janji untuk rawa terbuka.
- Tanah selalu beban terbesar. Tanah luar polos menghemat 11,96 ms per gambar, petak dekat 5,38 ms.
- Pohon, rumput dan air hampir tidak berpengaruh di tes lama itu.
- Fisika turun dari 10,00 ke 4,78 ms per langkah setelah daftar benda dekat roda dipakai.
- Menyeberang sungai sekitar 23 FPS. Belum pernah mencapai 30 stabil di sungai.
- Sudah dicoba dan tidak sepadan: Slope split (tanpa manfaat), Soft bed (+2,9%), Cached patch (+4,4% tetapi lebih lembut).
- Resolusi berbeda tidak boleh dibandingkan. Bandingkan dalam satu sesi, urutan dibalik, beberapa putaran.
- Browser server cocok untuk membandingkan gambar dan mencari bug, bukan menebak FPS HP.
- `textureGrad` lambat. Pakai `texture2D` atau `textureLod`.

## Acuan visual lama

Gambar referensi ada di chat, tidak disalin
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
- Saat kode mulai dipecah, pisahkan satu bagian per commit. Awali dengan data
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

## Ide besar yang menunggu keputusan pemilik
Dicatat 31 Desember 2026. Pemilik menyukai ide-idenya, tetapi belum memberi tanda mulai. Urutannya di [rencana utama](#rencana-utama-tanah-yang-mengingat).

Rute contoh sekitar 150 m: potongan dari rawa terbuka, dikerjakan di salinan halaman terpisah. Bukan pengganti rawa.
Yang berhasil dan ringan dipindahkan ke seluruh rawa. Isi: hutan gelap, lumpur dalam, tepi danau.

1. Cahaya pantulan dihitung di Blender sebelum main, lalu disimpan.
2. Memakai ulang gambar sebelumnya supaya tiap gambar cukup dihitung sebagian. Risiko: bayangan hantu.
3. Hutan jauh menjadi foto yang diperbarui bergiliran. Harapan: lebih ringan dan pop-up pohon berkurang.
4. Dunia difoto dengan kualitas film lalu ditempel ke bentuk 3D. Uji 20 m dulu. Risiko: melar saat kamera diputar, unduhan besar.
   **Uji tahap pertama selesai (31 Desember):** foto Blender dari kamera game di titik awal, `tools/lab/photo/target.jpg`. Pemilik menilai sangat fotorealistis.
   Satu foto 1100x494 butuh 328 detik. Belum ditempel ke game. Memfoto seluruh peta tidak berkelanjutan: terikat tempat, harus diulang tiap peta berubah.
5. Lumpur tergali, ban amblas, rumput rebah di jalur roda. Mengubah rasa menyetir, jadi perlu izin.
6. **Pengganti yang diusulkan untuk nomor 4: kotak bahan dan guru.** Belum disetujui.
   - Kotak bahan: tiap pohon, semak, batu, petak tanah, rumah difoto dan dihitung cahayanya di Blender sekali, lalu dipakai ulang di mana saja.
     Unduhan mengikuti jumlah jenis bahan, bukan luas peta.
   - Guru: tempat yang sama digambar Blender dan game, selisihnya diukur, lalu aturan cahaya dan warna game disetel supaya mendekati.
     Hasilnya aturan untuk semua tempat, bukan foto satu tempat. Perlu beberapa tempat acuan, supaya tidak hanya cocok di satu titik.
   - Foto tempat hanya untuk latar sangat jauh, misalnya pegunungan, beberapa lembar per wilayah.
   - Uji pertama: satu pohon, satu semak, satu petak tanah, di salinan rawa.
