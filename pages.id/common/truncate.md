# truncate

> Perkecil atau perbesar ukuran berkas ke ukuran tertentu.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/truncate-invocation.html>.

- Tetapkan ukuran 10 GiB pada berkas yang sudah ada, atau buat berkas baru dengan ukuran tersebut:

`truncate {{[-s|--size]}} 10G {{jalan/menuju/berkas}}`

- Perbesar ukuran berkas sebanyak 50 MiB, isi dengan lubang (yang terbaca sebagai byte nol):

`truncate {{[-s|--size]}} +50M {{jalan/menuju/berkas}}`

- Perkecil berkas sebanyak 2 GiB, dengan menghapus data dari akhir berkas:

`truncate {{[-s|--size]}} -2G {{jalan/menuju/berkas}}`

- Kosongkan isi berkas:

`truncate {{[-s|--size]}} 0 {{jalan/menuju/berkas}}`

- Kosongkan isi berkas, tetapi jangan buat berkas tersebut jika belum ada:

`truncate {{[-s|--size]}} 0 {{[-c|--no-create]}} {{jalan/menuju/berkas}}`
