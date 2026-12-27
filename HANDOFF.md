# Handoff Red Summit

Terakhir diperbarui: 27 Desember 2026.

## 1. Apa ini
Game off-road 4x4 3D di browser: angkut muatan lewat hutan, rawa, ngarai, sampai puncak. Dimainkan di HP Android (layar mendatar) dan komputer.
- Main: https://procontentagency1.github.io/Red-Summit/
- Teknologi: three.js 0.170.0 dan Rapier 0.14.0 dari jsDelivr. Model dibuat dengan Blender. Tidak ada build: file disajikan apa adanya.

## 2. Susunan repo
- `index.html`: SELURUH kode game (sekitar 3.600 baris, satu modul). Ini sumber aslinya.
- `tex/`, `snd/`, `*.glb`, `sky.hdr`: aset.
- `sw.js`, `manifest.webmanifest`, ikon: supaya bisa dipasang sebagai aplikasi.
- `tools/`: alat tes dan skrip pembuat aset. Bukan bagian game. Lihat `tools/README.md`.
- `IDEAS.md`: rencana bertahap yang sudah disetujui.

## 3. Kondisi sekarang
Sudah jalan: tiga jeep, misi antar, bengkel, derek, rawa, desa, hutan, sungai, puncak; tampilan sungai HD (hanya di satu tempat, dekat desa awal);
cipratan air dan lumpur; penghitung fps dan "Speed test" di menu ☰.

Jejak ban (dipasang 27 Desember): di sekitar jeep ada peta jejak tajam (`ownT`, 32×32 m, pola kembang ban), alur sedalam ±20 cm,
jeep tampak ambles ±10 cm di lumpur (hanya tampilan). Alur dalam tidak lagi dimatikan di HP lambat, dan digambar lebih dulu.
Bebannya di HP BELUM diukur: Speed test punya baris "Without deep tracks". Kalau bedanya besar, bicarakan dengan pemilik.
Rawa belum dapat jejak baru ini.

Performa (Speed test di HP pemilik, di jalur lumpur hutan):
- Cara lama menggambar tanah 19-21 fps, cara baru 28-30 fps. Angka biasa naik-turun 3-4.
- Setengah resolusi 38-41 fps. Mematikan pohon, rumput, atau air hampir tidak berpengaruh.
- Perbaikan fisika (di server: 4,8 ms jadi 2,2 ms per langkah) BELUM terukur di HP. Screenshot terakhir masih versi lama.
  Versi baru ditandai adanya baris "Physics, old way" di Speed test.

Masalah yang masih ada:
- Pemilik masih merasa lag.
- HP bisa menampilkan versi lama sampai 10 menit: GitHub Pages menyuruh simpan 10 menit, dan `sw.js` tidak memaksa ambil baru.
- Bentuk pohon, rumput, rumah, dan batu terlihat sederhana (dibuat lewat kode).
- Kompresi tekstur belum dikerjakan.

Langkah berikutnya: tahap 1 di `IDEAS.md` (ukur fps di HP, versi baru langsung masuk, Speed test lebih teliti). Tunggu pemilik bilang mulai.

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
    cd test && PAGE=_o2 OUT=ex_o1.txt node exact.js && PAGE=_o2 OUT=ex_o2.txt node exact.js && PAGE=_t2 OUT=ex_t1.txt node exact.js && python3 -I cmp.py

Hasil yang benar: `old vs old` dan `old vs new` sama-sama `first difference at step None`. Perintah ini perlu bash.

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
