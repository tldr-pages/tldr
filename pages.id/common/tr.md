# tr

> Ubah karakter: lakukan penggantian berdasarkan karakter tunggal dan himpunan karakter.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/tr-invocation.html>.

- Ganti semua kemunculan karakter dalam berkas, lalu cetak hasilnya:

`tr <{{jalan/menuju/berkas}} {{karakter_dicari}} {{karakter_pengganti}}`

- Ganti semua kemunculan karakter dari keluaran perintah lain:

`echo {{teks}} | tr {{karakter_dicari}} {{karakter_pengganti}}`

- Petakan setiap karakter dari himpunan pertama ke karakter yang bersesuaian pada himpunan kedua:

`tr <{{jalan/menuju/berkas}} '{{abcd}}' '{{jkmn}}'`

- Hapus semua kemunculan himpunan karakter tertentu dari masukan:

`tr <{{jalan/menuju/berkas}} {{[-d|--delete]}} '{{karakter_masukan}}'`

- Ringkas rangkaian karakter yang identik menjadi satu karakter saja:

`tr <{{jalan/menuju/berkas}} {{[-s|--squeeze-repeats]}} '{{karakter_masukan}}'`

- Ubah isi berkas menjadi huruf kapital:

`tr <{{jalan/menuju/berkas}} "[:lower:]" "[:upper:]"`

- Hapus karakter yang tidak dapat dicetak dari berkas:

`tr <{{jalan/menuju/berkas}} {{[-cd|--complement --delete]}} "[:print:]"`
