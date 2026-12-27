# Alat tes dan skrip pembuat aset

Game yang dimainkan ada di akar repo. Folder ini hanya alat; mengubahnya tidak mengubah game.

## Menyiapkan
    sh tools/setup.sh          # membuat tools/web (salinan game) dan memasang pustaka tes
    cd tools && sh build.sh    # membangun web/index.html dari index.pre-ford.html + ford/*.py
Perlu: Python 3.13 (Pillow 13.0, numpy 2.5), Node 22, Playwright dengan Chromium, Blender sebagai modul Python (bpy 5.3.1), ffmpeg.

Diuji pada 27 Desember 2026: build.sh menghasilkan index.html yang sama persis dengan game saat itu.
Kalau nanti index.html di akar diubah langsung, index.pre-ford.html jadi ketinggalan; index.html yang berlaku.

## Isi
- `build.sh`, `chk.sh`, `index.pre-ford.html`, `ford/patch|splash|perf|lean.py`: cara game dibangun sekarang.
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
