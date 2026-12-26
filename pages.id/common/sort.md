# sort

> Urutkan baris-baris dalam berkas teks.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html>.

- Urutkan isi berkas secara menaik:

`sort {{jalan/menuju/berkas}}`

- Urutkan isi berkas secara menurun:

`sort {{[-r|--reverse]}} {{jalan/menuju/berkas}}`

- Urutkan isi berkas tanpa membedakan huruf besar-kecil:

`sort {{[-f|--ignore-case]}} {{jalan/menuju/berkas}}`

- Urutkan isi berkas berdasarkan urutan angka, bukan urutan abjad:

`sort {{[-n|--numeric-sort]}} {{jalan/menuju/berkas}}`

- Urutkan `/etc/passwd` secara numerik berdasarkan kolom ke-3 dan seterusnya pada setiap baris, menggunakan `:` sebagai pemisah kolom:

`sort {{[-t|--field-separator]}} : {{[-k|--key]}} 3n /etc/passwd`

- Urutkan `/etc/passwd` secara numerik berdasarkan kolom ke-3, dan jika isi kolom ke-3 sama, urutkan berdasarkan kolom ke-4 sebagai angka dengan eksponen:

`sort {{[-t|--field-separator]}} : {{[-k|--key]}} 3,3n {{[-k|--key]}} 4,4g /etc/passwd`

- Urutkan isi berkas dan hanya pertahankan baris yang unik:

`sort {{[-u|--unique]}} {{jalan/menuju/berkas}}`

- Urutkan isi berkas dan tulis hasilnya ke berkas keluaran tertentu (dapat digunakan untuk mengurutkan berkas di tempat):

`sort {{[-o|--output]}} {{jalan/menuju/berkas_keluaran}} {{jalan/menuju/berkas_masukan}}`
