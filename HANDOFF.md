# Handoff Red Summit

Terakhir diperbarui: 1 Januari 2027.

## 1. Apa ini
Game off-road 4x4 3D di browser: angkut muatan lewat hutan, rawa, ngarai, sampai puncak. Dimainkan di HP Android (layar mendatar) dan komputer.
- Main: https://procontentagency1.github.io/Red-Summit/
- Teknologi: three.js 0.170.0 dan Rapier 0.14.0 dari jsDelivr. Model dibuat dengan Blender. Tidak ada build: file disajikan apa adanya.

## 2. Susunan repo
- `index.html`: SELURUH kode game (sekitar 4.800 baris, satu modul). Ini sumber aslinya.
- `lab/`: photo lab dan rawa terbuka, terpisah dari game. Berkas `s_*` milik rawa terbuka. Rawa juga memakai
  `g*`, `plants*` milik photo lab serta `jeep.glb`, `snd/` dan `tex/splash.jpg` milik game.
- `tex/`, `snd/`, `*.glb`, `sky.hdr`: aset game.
- `sw.js`, `manifest.webmanifest`, ikon: supaya bisa dipasang sebagai aplikasi.
- `tools/`: alat tes dan skrip pembuat aset. Bukan bagian game. Lihat `tools/README.md`.
- `IDEAS.md`: cara kerja rawa terbuka, kritik, rencana dan pelajaran dari pengukuran.

## 3. Kondisi sekarang

Ada empat halaman. Menu untuk memilih: https://procontentagency1.github.io/Red-Summit/lab/menu.html

| Halaman | Isi | Status |
|---|---|---|
| `/` (`index.html`) | Game lengkap, versi **20261231.13** | Dimainkan pemilik di HP. Tidak disentuh oleh pekerjaan lab |
| `/lab/` (`lab/index.html`) | Photo lab: contoh 20 meter | **Jangan diubah.** Pemilik memakainya sebagai pembanding |
| `/lab/trail.html` (`lab/trail.js`) | Jalur lumpur: salinan rawa untuk rencana "tanah yang mengingat" | **Dikerjakan di sini.** Versi 6: fps dan rasa responsif didahulukan. Versi 5 di HP: 23,6 fps |
| `/lab/swamp.html` (`lab/swamp.js`) | Rawa terbuka 512 x 512 m, bebas jelajah | Jangan disentuh sampai hasil jalur lumpur lolos. Versi 2 di HP: 22,5 fps (29 tanpa melukis tanah). Versi 4 di HP: 24,5 fps. Versi 6 di HP: 25,9 fps |

**Langkah 0, jalur lumpur (1 Januari).** Semua di `lab/trail.js`:
- Letak hutan, kayu dan batu dibaca dari `lab/s_forest.json` (dari `tools/lab/forest.js`). Jalan baru hanya mencabut yang berdiri di atasnya (`onRoute`, `inGap`).
- Tinggi air hanya lewat `waterAt(x,z)` di JavaScript dan `WATER(p)` di shader. Letak di peta hanya lewat `LU(p)`. Jangan menulis angka 0 atau `SIZE` langsung.
- Memori grafis diambil HP: posisi dan jejak disimpan di `sessionStorage`, halaman dimuat ulang (`remember`, `resume`).
- Rute contoh `ROUTE` 169 m dengan empat jenis lumpur (`ZONES`, `KIND_`): basah licin, tebal lengket, genangan keruh, tanah gembur. Baru tampilannya; fisika lumpur belum berbeda (langkah 5).
- **Tanjakan dan penanda (versi 2):** `lab/s_world.json` berisi bukit, papan, patok dan kain yang sudah dibangun. Jangan diedit tangan: ubah `tools/lab/world.json`, lalu jalankan `route_map.py` dengan nama keempat.
  Bukit dijumlahkan lewat `hillAt`. Papan mencari tempat kosong di dekat percabangan, arah panahnya dihitung. Semua penanda ada dalam satu jaring (`marks`), rebah saat ditabrak dan tegak lagi, tanpa benda padat.
  Tepi jalan lebih kering dan terang (`bank` di `paint`), rumput mundur dari jalan. Ini berlaku untuk semua jalan di halaman ini.
  Terukur di server (versi 1 lawan 2): hutan 560/565 ms, danau 546/547 ms. Rute tiga kali tanpa nyangkut, `marks.js`, `lost.js` dan tombol lolos. `ESC=6,5`: satu titik macet di batu dekat (55, 11), sama seperti versi 1; tombol Put back tersedia.
- Speed test punya dua kasus baru: Half-size numbers (`halves`) dan Packed photographs (`packed`, membaca foto seperempatnya saja, peniru ASTC).
- Terukur di server: setir identik dengan versi 6 kalau data hutan tidak dibulatkan; dunia dinaikkan 3,25 m gambarnya tetap; beban 570/533 ms lawan 587/531 (hutan/danau).
- Peta rawa versi 3: `tools/lab/route_map.jpg`, digambar dari `tools/lab/world.json`. **Disetujui dan dikunci pemilik 1 Januari.** Cara mengubahnya: [rancangan dunia](IDEAS.md#rancangan-dunia-yang-bisa-diubah).

**Langkah 1-awal dan 1a, ingatan tanah (versi 3, 1 Januari).** Berkas sendiri: `lab/t_mud.js`, tanpa gambar, bisa dites dengan `node mud.js`.
- Jaring 8 cm di sekitar jeep (82 m): tinggi terhadap tanah asli, kebasahan, jumlah lintasan. `roll` menggali dan mendorong lumpur ke pinggir, `slump` melongsorkan pinggir yang terlalu curam.
  Sifat tiap jenis lumpur ada di `SOFT` dan `softAt` di `trail.js` (dalam terbesar, kecepatan menggali, bagian yang ke pinggir, kemiringan, kebasahan).
- Disimpan per petak 2,56 m di IndexedDB `rs-ground`, setiap 4 detik dan saat halaman ditutup, bersama 200 tapak ban terakhir. Petak yang tanahnya berubah dibuang sendiri (`print`), sisanya tetap.
  Paling banyak 6.000 petak. Kalau IndexedDB tidak ada, jejak hanya hidup selama halaman terbuka. Tombol **Clear tracks** menghapus semuanya.
- Di shader: `mudT`, `mudK`. **Shader tanah sekarang memakai 16 dari 16 tekstur.** Tambahan berikutnya harus menggabungkan `okT` atau yang lain.
- Fisika tidak berubah: hasil `drive_route.js` sama persis dengan versi 2. Jeep hanya digambar lebih rendah (`sinkNow`).
- Silau matahari di genangan dangkal diredam (bercak putih, sudah ada sejak versi 2).
- Terukur di server: alur lumpur tebal 4,9 cm setelah 1 kali lewat, 15,2 cm setelah 5 kali, tetap 15,2 cm setelah halaman dibuka lagi (`ruts.js`). Beban di depan alur 557 ke 564 ms.
- Speed test punya kasus baru: Ground forgets (tanpa ingatan tanah). Speed test ikut menggali alur di jalurnya.
- Belum: 1b (bahan tanah dari Blender), 1c (cahaya berarah).

**Fps didahulukan (1 Januari).** Pemilik mengeluh di bawah 30 fps. Syaratnya: performa naik, kualitas visual di mata jangan turun. 1b ditahan sampai ini beres.
- Rawa terbuka versi 6 di HP, 1100 x 442: 25,9 fps (38,7 ms). Tanpa penghalus tepi 25,7 ms, resolusi 70% 25,3, tanpa melukis tanah 33,1, tanah polos 33,1, tanpa jeep 34,0, tanpa tanaman 34,1, tanpa pantulan 37,8. Prosesor 5,9 ms.
  Penghalus tepi adalah beban tunggal terbesar: sekitar 13 ms.
- Jalur lumpur sejak versi 4: Speed test mengukur penghalus tepi lain. Smart edges: satu contoh, lalu `edgeM`.
  Di server Smart edges 780 ke 602 ms (hutan), 718 ke 548 (danau), kedipan saat kamera bergerak turun 20-40% (diukur sebelum penajaman ditambahkan). Two-sample tidak lebih ringan di server.
- **Versi 5 di HP:** 23,6 fps (42,3 ms, terburuk 100 ms). Tanpa penghalus tepi 27,8, Smart edges 28,6, resolusi 70% 27,1, tanah polos 30,1, Half-size 34,7, tanpa jeep 35,0, tanpa melukis tanah 36,1, tanpa tanaman 36,9, Packed 37,8, pantulan 38,0, prosesor 7,1.
- **Versi 6: pemilik merasa slow motion dan tidak responsif. Penyebabnya nyata:** `frame` membuang waktu di atas 50 ms, jadi gambar 100 ms berjalan 0,50 kali waktu nyata. Sekarang sampai 250 ms tetap 1,00 kali.
  Pegas kamera (`follow`) dihitung dalam langkah kecil; tanpa itu kamera menghadap ke langit saat gambar lambat. Diuji pada 16,7, 42, 100 dan 250 ms.
  Paling banyak dua gambar menunggu di GPU (`waiting`, `queue`), supaya setir tidak terlambat. Pengaruhnya di HP belum diketahui; kasus Long queue di Speed test mematikannya.
  Jejak disimpan 3 petak tiap setengah detik (`mud.save(3)`), bukan semuanya tiap 4 detik.
  Half-size numbers sekarang selalu aktif (`MED`). Smart edges jadi bawaan setelah daun dipotong di tengah (`one_`); tombol **Edges: fast/fine** kembali ke empat contoh dan memuat ulang halaman.
  `swamp.js` dan `index.html` belum mendapat perbaikan ini. Periksa apakah keduanya juga membuang waktu.
- 1b baru sebagian: `tools/lab/soil.py` membuat lumpur dan serasah (tanah gembur belum dijalankan). Hasilnya belum dipasang dan belum dinilai. Jumlah dan ukuran gambar sama dengan yang lama.
- **Jalan utama dilebarkan (versi 5, disetujui pemilik).** Rute contoh sekitar 4 m menjadi 6-7 m. `WIDE` di `trail.js` (1 = lebar lama): sampai 1,5 m dari tengah, tempat roda, tidak berubah; tepinya didorong keluar.
  Pohon, semak dan batu ikut mundur (`onRoute`). Jalur samping tetap sempit. Di peta penuh nanti: jalan utama lebar, jalur rahasia sempit.
  Terukur di server (versi 4 lawan 5): hutan 772/766 ms, danau 734/740 ms. Satu titik macet di batu dekat (55, 12) tetap ada, tombol Put back tersedia.

**Rawa terbuka.** Teknik photo lab dipakai di dunia luas. Setir, gearbox, kamera dan suara disalin
kata demi kata dari game. Belum ada misi, derek, bengkel atau simpanan. Cara kerja, angka dan
kekurangannya: [rawa terbuka](IDEAS.md#rawa-terbuka).

**Kata pemilik (31 Desember):**
- Photo lab di HP sangat lancar dan jauh lebih nyata dari rawa lama. Itu kesan, bukan angka.
- Padang rumput kuning yang terang dan berkabut ditolak keras. Yang disukai: hutan rapat, cahaya
  menembus daun, bayangan gelap, pakis, batu, serasah basah.
- Foto lab sedikit pucat, terutama jeep. Di rawa terbuka warnanya sudah dinaikkan.
- Bintik pada pohon yang dibuat tembus pandang dan bercak putih di tepi air ditolak. Keduanya sudah diperbaiki.
- Yang ia mau: **Look: NEW dari photo lab, tetapi luas dan bisa dijelajahi**. Rawa terbuka versi 2 memakai matahari, warna,
  pantulan dan foto hutan photo lab. Benda jauh yang berkedip dan muncul mendadak dikeluhkan, sudah dikurangi.
- Dari [acuan cahaya baru](IDEAS.md#acuan-cahaya-baru) ia setuju ide 1 dan 2, bukan ide 3.
- Loading sampai sekitar 1 menit boleh.

**Versi 3 (31 Desember):** petak tanah dilukis sampai 8 sekaligus dalam satu kali gambar dan hanya yang terlihat (`paintGround`);
peta kasar 3072²; pencahayaan menyesuaikan tempat (`expo`, `open_`, dari `openAt`); pohon 3D sampai 40 m dengan pergantian
lambat; benda padat yang jauh dimatikan di fisika (`wakeSolids`); Speed test 8 kasus dengan waktu prosesor.
Terukur di server: pop-up per meter turun 3-10 kali, setir identik, tanah yang terlihat selalu tajam saat melaju. Pengaruh ke fps HP belum diketahui.

**Versi 5 (foto disetujui pemilik):** satu langit untuk seluruh peta.
Foto hutan tidak lagi dipasang di langit. Keterbukaan tempat disimpan di `skyT.a` dan dibaca per titik (`op_`), jadi warna mengikuti tempat, bukan kamera.
Diperiksa dengan `tools/lab/tone_walk.js`.

**Versi 6 (lebih ringan, tampilan dijaga sama):** bayangan jeep digambar dari salinan sederhana (`shades`); batang pohon di atas 29 m memakai
bentuk ringan (`thinTo`); daun dipotong mengikuti garis luarnya (`leafHull`) dan sisi depan tajuk digambar dulu (`crownMat`);
hanya rumput di depan kamera yang dikirim (`cullLawns`); relief daun hanya di dekat kamera. Angka fps diberi kotak gelap.
Speed test punya kasus baru: No edge smoothing. Terukur di server: hutan 782 ke 714 ms, danau 672 ke 638 ms, segitiga hutan 403 ribu ke 331 ribu.
Perubahan mendadak per 3 m (`fade.js`, per bagian): rumput 0,89/1,10% ke 0,75/0,45%, seluruh gambar 0,46/0,94% ke 0,43/0,80%. Pohon belum membaik.
Dicoba dan dibuang karena tidak membantu: tanah yang melebur antar jaring, tepi lukisan tanah yang lebih lebar, pergantian pohon yang lebih lambat.
Belum dikerjakan: penajaman gambar saat resolusi otomatis turun.

**Speed test versi 4 di HP:** 24,5 fps (40,8 ms), resolusi 70% 30,9 fps, tanpa melukis tanah 26,8, prosesor 7 ms. Tidak ada satu penyebab utama lagi.
Menurunkan resolusi adalah pilihan terakhir menurut pemilik.

**Uji foto Blender:** satu foto acuan selesai (`tools/lab/photo/target.jpg`), belum ada yang masuk ke game. Kesimpulan dan usulan penggantinya: nomor 4 dan 6 di `IDEAS.md`, bagian Ide besar.

**Berikutnya:**
1. Minta hasil **Speed test** jalur lumpur versi 6 dari HP (sekitar 2 menit), tipe HP, dan jawaban "seru" atau "belum" untuk alur lumpur versi 3. Sesudah itu 1b.
2. Minta pendapat pemilik tentang rumput dan cahaya luar hutan (versi 4: rumput rapat hijau-emas, langit biru, daun menyala melawan matahari).
3. [Rencana utama, tanah yang mengingat](IDEAS.md#rencana-utama-tanah-yang-mengingat), langkah demi langkah. Langkah 0 dan 1a menunggu hasil HP. Rencananya final dan dikunci pemilik. Sisa [daftar kritik](IDEAS.md#daftar-kritik-dan-urutan-kerja) menyusul.
4. Memindahkan teknik ini ke `index.html` hanya setelah pemilik setuju.

Belum diketahui: angka FPS photo lab dan rawa terbuka di HP, hasil HP versi .13, dan tampilan muatan di rak
jeep baru. Salinan artifact pemilik di claude.ai belum ikut diperbarui.

Laporan harian sampai 31 Desember dihapus supaya tidak membingungkan. Masih ada di riwayat:
`git show 9e1b36a:HANDOFF.md` dan `git show 9e1b36a:IDEAS.md`.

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

**Rawa terbuka dan photo lab** punya alat sendiri di `tools/lab`. Lihat [tools/README.md](tools/README.md#photo-lab-dan-rawa-terbuka).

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
