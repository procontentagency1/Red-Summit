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
