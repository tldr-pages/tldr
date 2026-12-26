# man

> Format dan tampilkan halaman manual.
> Lihat juga: `whatis`, `apropos`.
> Informasi lebih lanjut: <https://manned.org/man>.

- Tampilkan halaman manual untuk perintah:

`man {{perintah}}`

- Buka halaman manual untuk perintah di peramban (`=nama_peramban` dapat dihilangkan jika `$BROWSER` sudah diatur):

`man {{[-H|--html=]}}{{nama_peramban}} {{perintah}}`

- Tampilkan halaman manual untuk perintah dari bagian 7:

`man 7 {{perintah}}`

- Tampilkan daftar semua bagian yang tersedia untuk perintah:

`man {{[-f|--whatis]}} {{perintah}}`

- Tampilkan jalur yang digunakan untuk mencari halaman manual:

`man {{[-w|--path]}}`

- Tampilkan lokasi halaman manual, bukan isi halaman manual itu sendiri:

`man {{[-w|--where]}} {{perintah}}`

- Tampilkan halaman manual menggunakan locale tertentu:

`man {{[-L|--locale]}} {{locale}} {{perintah}}`

- Cari halaman manual yang mengandung string pencarian tertentu:

`man {{[-k|--apropos]}} "{{string_pencarian}}"`
