# Alat tes dan skrip pembuat aset

Game yang dimainkan ada di akar repo. Folder ini berisi alat bantu. Sumber permainan tetap di akar repo.

## Menyiapkan
    sh tools/setup.sh          # membuat tools/web (salinan game) dan memasang pustaka tes
Untuk menguji game siapkan Python 3 dengan Pillow dan NumPy, Node 22 serta Playwright dengan Chromium. Skrip pembuatan aset tertentu juga memerlukan Blender sebagai modul Python (bpy 5.3.1) atau ffmpeg.

**Sumber asli game adalah `index.html` di akar repo.** `build.sh`, `index.pre-ford.html`, dan `ford/patch|splash|perf|lean.py` hanyalah arsip
cara game disusun sampai 27 Desember 2026. Jangan dipakai untuk membuat game: perubahan yang lebih baru akan hilang.

## Pemeriksaan tanah

Untuk memeriksa pita di bawah tangga sungai, siapkan `_t2.html` menurut
[HANDOFF bagian 6](../HANDOFF.md#6-cara-menguji). Dari `tools/test` jalankan

    node river_seam.js ../web/seam
    python3 -I river_seam.py ../web/seam

Kamera di FOREST 660 setelah 20 frame simulasi. Hanya 194 baris bawah
yang dirender. `both` hijau untuk detail, merah untuk dasar. `near` dan
`base` mengisolasi masing-masing lapisan. `noRelief` menonaktifkan perubahan
tinggi detail dalam salinan shader. `normal` memakai warna asli tanah tanpa
objek lain. Skrip membaca 340 × 174 piksel kiri bawah. Piksel campuran di
tepi tidak dihitung sebagai milik satu lapisan. `repeat` menguji kestabilan,
`step` menggeser pusat 31,25 cm, `before/after` mengapit batas pembulatan
dengan jarak 1 mm. Akhiran Z untuk sumbu kedua. Ini tes gambar saja.

Dari `tools/test`, jalankan `node ground_tips.js` untuk menguji perhitungan
ujung alur dari kode asli dengan masukan buatan. Tes ini tidak memerlukan
browser. Untuk menguji gambar, ikuti [HANDOFF bagian 6](../HANDOFF.md#6-cara-menguji) sampai ada dua salinan
di `tools/web`. Gunakan `_o2.html` untuk versi sebelum perubahan dan `_t2.html`
untuk versi baru. Jika perbaikan sudah ada di HEAD, gunakan revisi pembanding
yang sesuai saat membuat _o2. Untuk versi 20261230.2 acuannya `e8cfe6a:index.html`.
Dari direktori `tools/test` jalankan

    node ground_capture.js _o2 ../web/ground-before
    node ground_capture.js _t2 ../web/ground-after
    python3 -I ground_diff.py ../web/ground-before ../web/ground-after

Kedua sesi memotret dua kondisi di rute hutan pada 64 m, 1100 × 494, POM 0.
Berkas `mud-*.png` memakai kamera berkendara. `ruts-*.png` memakai kamera rendah
setelah membuat jejak. Tiap pasangan membandingkan gambar awal dengan
pergeseran pusat detail 31,25 cm tanpa menggerakkan kamera, jeep atau waktu.
Versi dengan uGrid juga memotret pergeseran 1 mm melintasi batas pembulatan.
Buka PNG untuk menilai bentuk alur, ketajaman tapak dan kilap lumpur secara visual.
Simpan hasil di direktori terpisah agar pengujian berikutnya tidak menimpa acuan.

`ground_diff.py` menghitung piksel yang berubah lebih dari 8 tingkat pada
salah satu kanal RGB. `control` harus nol untuk render ulang diam. `peak`
ialah selisih maksimum satu kanal. Lihat catatan pengukuran di riwayat git.
Hasil ini tidak mengukur FPS. Periksa juga saat berkendara,
terutama belokan dan mundur. Jangan menghapus detail untuk mengejar angka rendah.

## Gambar River test

Sesudah membuat `_t2.html` sesuai HANDOFF bagian 6, dari `tools/test`:

    node river_capture.js ../web/river-shots
    node river_capture.js ../web/river-pom --pom

Skrip menjalankan fisika dan pembaruan cetakan di rute FOREST 660 m.
Layar diambil setelah 20 frame pemanasan, lalu sesudah 32 dan 62 frame
mengemudi. Di setiap titik, gambar Normal, Skip maps, Skip reflections,
Flat regular dan Normal lagi tanpa memajukan simulasi. Periksa PNG
1100 × 494. Berkas `*-maps.png` melewati peta lokal, `*-reflections.png`
melewati kilap dan pantulan tanah basah khusus kelompok FORD.
`*-regular.png` memberi warna polos pada tanah luar selain FORD.
Petak dekat, permukaan air sungai dan simulasi jejak tetap aktif.

Skrip memeriksa geometri, jumlah segitiga dan panggilan gambar setiap
pasangan. Pengulangan Normal harus tetap dalam toleransi 8/255 per
kanal RGB. Ketiga mode diagnostik harus mengubah gambar di atas toleransi.
Ulangi perhitungan dengan `python3 -I ground_diff.py --river ../web/river-shots`.
Tes tahap 4 tersedia di `a94232b`. Gunakan River test di HP untuk
mengukur waktu.

## Tes otomatis dan pengukuran HP

Dari `tools/test` dengan _t2 siap, jalankan `node speed.js`, `node speed.js terrain`
dan `node river.js`. Periksa pemulihan save, posisi kendaraan, muatan, pergantian
shader dan penyalinan hasil. Tes otomatis menggunakan waktu buatan. Angka HP
diambil dari tombol Speed test, Terrain test atau River test dalam permainan.

## Isi
- `build.sh`, `chk.sh`, `index.pre-ford.html`, `ford/patch|splash|perf|lean.py`: arsip, jangan dipakai.
- `test/`: `play.js` menjalankan game di Chromium, `mk.py` membuat halaman uji, `exact.js`+`cmp.py` membandingkan nyetir langkah demi langkah,
  `phys.js` dan `cpu.js` waktu fisika dan prosesor, `prof6.js`/`prof7.js` waktu per gambar, `deploy.js` cek muat, `shot_*.js` foto perbandingan.
  Banyak `r*.js` dan lainnya adalah uji sekali pakai; sebagian mungkin sudah tidak cocok dengan game sekarang.
- `ford/bake.py`, `veg/grade.py`: tekstur sungai dan warna tanaman (diuji, hasilnya sama persis).
- `veg/atlas.py`, `veg/*.js`: lembar daun dan pohon.
- `hd/`, `jeep/`, `work/jeep.sculta`: jeep. `hd/car.py` menerima `hd/tex.py` sebagai argumen pertama.
- `mill/`, `village/`, `ph/tools/`: kincir, desa, batu pindaian.
- `dl*.py`, `ph.py`, `ph2.py`, `cut.py`, `sheet*.py`: mengunduh bahan, memotong suara, lembar contoh.

## Yang tidak disimpan
- Bahan unduhan (foto, model, rekaman suara mentah). Sumbernya Poly Haven, ambientCG, LaSonothèque, OpenGameArt.
  `dl*.py` dan `ph/tools/get.py` mengunduh sebagian. Foto untuk `veg/atlas.py` (dl/tex) dan tekstur kincir/desa tidak punya skrip unduh;
  nama Poly Haven-nya: bark_brown_02, fern_02, grass_medium_01, island_tree_02, pine_bark, pine_tree_01, tree_small_02,
  forest_floor, forrest_ground_01, leafy_grass, grey_roof_tiles, roof_planks, roof_slates_02, stacked_stone_wall, stone_grey, weathered_planks.
- Untuk `veg/grade.py`, foto asli sebelum diwarnai ada di riwayat git:
  `git show 9738ab4~1:tex/veg.webp > tools/veg/veg.webp` (begitu juga red_d, dry_d, mud_d, turf_d .jpg).
- File antara (.blend, hasil bake) dan foto hasil tes: bisa dibuat ulang.
- Argumen dan urutan menjalankan skrip Blender tidak tercatat lengkap. Skrip Blender belum dijalankan ulang dari repo.
- Skrip tambalan sekali pakai dari awal pengerjaan: hasilnya sudah ada di dalam game.

## Pemeriksaan rawa
Setelah bagian 6 di `HANDOFF.md`, dari `tools/test`: `node swamp.js` menguji Swamp test dengan jam buatan.
`node swamp_capture.js _t2 folder` memotret delapan sudut tetap beserta panggilan gambar dan segitiganya.
`python3 -I tone.py gambar...` mencetak titik hitam, kontras, saturasi dan warna untuk dibandingkan dengan foto acuan.

## Photo lab dan rawa terbuka

Semua di `tools/lab`. Jalankan `sh tools/setup.sh` sekali lebih dulu.

Membuat aset (perlu Blender: `pip install bpy`), dari Poly Haven, CC0:
- `fetch.py` mengunduh. `cook.py` memotret tanaman dan menyederhanakan model.
- `pack.py` menyusun aset photo lab. **Jangan dijalankan ke `lab/`**: halaman itu pembanding dan tidak diubah.
- `pack_swamp.py` menyusun aset rawa terbuka (`s_*`).

Tes rawa terbuka, masing-masing satu sampai dua menit:

    node swamp.js folder "0,8,-0.3,1.5,0,0,1,p"   # foto: x, z, arah, detik menyetir, putar kamera, tinggi, zoom, p = ikut jalan
    TIME=1 node swamp.js folder                    # berat tiap bagian
    ESC=8,3 node swamp.js folder                   # 8 titik acak (benih 3): jeep harus bisa pergi 14 m sendiri
    node phys.js a.txt                             # waktu fisika, dan catatan setir untuk dibandingkan dengan cmp
    AT=0 node cost.js                              # berat tiap bagian (0 hutan, 1 air). QUICK=1 hanya totalnya
    node cull.js                                   # tidak boleh ada yang hilang dari layar
    node pop.js                                    # seberapa banyak gambar jauh melompat
    node fade.js                                   # yang berubah saat jeep maju 3 m, kamera diam
    node sharp.js                                  # tanah yang terlihat sudah tajam saat melaju dan memutar kamera?
    node tone_walk.js foto                         # hutan ke danau: apakah langit dan warna masih berubah sendiri?
    node cpu.js                                    # kerja prosesor per fungsi
    node ui_swamp.js foto.png                      # tombol dan sentuhan di layar seukuran HP
    TEST=1 node ui_swamp.js foto.png               # Speed test sampai selesai

Jalur lumpur (`lab/trail.js`): tes di atas dengan `JS=../../lab/trail.js`, ditambah

    node drive_route.js                            # menyetir rute contoh tiga kali, tidak boleh nyangkut
    node lost.js folder                            # memori grafis diputus paksa: harus kembali ke tempat dan jejak yang sama
    node mud.js                                    # ingatan tanah tanpa gambar, beberapa detik: menggali, pinggir, longsor, pergi lalu kembali
    node ruts.js folder                            # alur 1 lawan 5 kali lewat, tetap ada setelah halaman dibuka lagi, lalu dihapus
    node marks.js folder                           # menabrak papan dan patok: harus rebah, tegak lagi, dan tidak menahan jeep
    node land.js land.json && python3 -I route_map.py land.json world.json route_map.jpg ../../lab/s_world.json   # periksa dan gambar rancangan rawa, tulis yang dibaca game
    node forest.js ../../lab/s_forest.json         # merekam ulang letak hutan dari swamp.js (hanya kalau memang perlu)

`JS=/path/swamp.js` di empat tes itu menguji versi lain. Paling banyak dua sekaligus, karena tiap tes memakai beberapa inti prosesor. Photo lab: `shoot.js` dan `ui.js`.
Nilai warnanya dengan `python3 -I tools/test/tone.py foto.png`.

## Foto acuan dari Blender
Di `tools/lab/photo`. Potongan rawa di titik awal, dibangun ulang dari pindaian penuh Poly Haven (CC0). Bukan bagian game.

    node export.js land.json now.png                      # ambil tanah, pohon dan kamera dari rawa
    python scene.py land.json <pindaian> a.blend          # <pindaian> berisi m/, t/, h/ dari fetch.py; termasuk m:pine_tree_01:1k (sekitar 1 GB)
    python view.py a.blend land.json foto.exr 0 110 1     # titik kamera 0, 110 sampel, ukuran penuh
    python grade.py foto.exr foto.jpg 1.9                 # perlu OpenImageIO

Perlu sekitar 8 GB memori. `target.jpg` adalah hasilnya.
