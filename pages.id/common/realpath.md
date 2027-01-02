# realpath

> Tampilkan jalur absolut hasil resolusi untuk berkas atau direktori.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/realpath-invocation.html>.

- Tampilkan jalur absolut untuk berkas atau direktori:

`realpath {{jalan/menuju/berkas_atau_direktori}}`

- Syaratkan semua komponen jalur harus ada:

`realpath {{[-e|--canonicalize-existing]}} {{jalan/menuju/berkas_atau_direktori}}`

- Proses komponen `..` sebelum tautan simbolik:

`realpath {{[-L|--logical]}} {{jalan/menuju/berkas_atau_direktori}}`

- Nonaktifkan ekspansi tautan simbolik:

`realpath {{[-s|--no-symlinks]}} {{jalan/menuju/berkas_atau_direktori}}`

- Sembunyikan pesan galat:

`realpath {{[-q|--quiet]}} {{jalan/menuju/berkas_atau_direktori}}`
