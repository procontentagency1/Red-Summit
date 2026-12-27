# Red Summit: aturan untuk AI agent

Baca dulu seluruh @HANDOFF.md. Rencana ke depan ada di `IDEAS.md`.

## Bicara dengan pemilik game
- Bahasa Indonesia, santai, sederhana. Jelaskan istilah teknis. Dia tidak hafal detail: ingatkan konteksnya.
- Jujur: bilang apa yang belum diuji. Browser di server bukan HP.
- "Jangan diubah dulu" atau "rencanakan dulu" berarti jangan mengubah apa pun.
- Token pemilik terbatas: hemat, baca file seperlunya saja.

## Aturan yang tidak boleh dilanggar
1. Sumber asli game adalah `index.html`. Edit langsung. Jangan membangunnya dari `tools/` (itu arsip cara lama).
2. Fisika dan rasa menyetir jeep tidak berubah, kecuali diminta.
3. Kualitas visual tidak dikorbankan demi fps.
4. Grafis naik harus dijaga beratnya: ukur sebelum dan sesudah. Kalau tidak jelas lebih bagus, jangan dipasang.
5. Kalau jeep jatuh dari rute, selalu ada jalan untuk naik kembali.
6. Semua teks di dalam game berbahasa Inggris.
7. Repo ini publik: jangan masukkan kunci, token, atau data pribadi.
8. Data simpanan pemain lama harus tetap terbaca (`rs-save` di localStorage).
9. Selesai bekerja: perbarui bagian "Kondisi sekarang" di `HANDOFF.md`.
