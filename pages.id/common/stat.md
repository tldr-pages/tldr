# stat

> Tampilkan informasi berkas dan sistem berkas.
> Lihat juga: `file`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/stat-invocation.html>.

- Tampilkan properti berkas tertentu seperti ukuran, izin akses, tanggal pembuatan, tanggal akses, dan lainnya:

`stat {{jalan/menuju/berkas}}`

- Tampilkan properti berkas tertentu, hanya berupa data hasil mentah tanpa label:

`stat {{[-t|--terse]}} {{jalan/menuju/berkas}}`

- Tampilkan informasi tentang sistem berkas tempat berkas tertentu berada:

`stat {{[-f|--file-system]}} {{jalan/menuju/berkas}}`

- Tampilkan hanya izin akses berkas dalam format oktal:

`stat {{[-c|--format]}} "%a %n" {{jalan/menuju/berkas}}`

- Tampilkan pemilik dan grup dari berkas tertentu:

`stat {{[-c|--format]}} "%U %G" {{jalan/menuju/berkas}}`

- Tampilkan ukuran berkas tertentu dalam byte:

`stat {{[-c|--format]}} "%s %n" {{jalan/menuju/berkas}}`
