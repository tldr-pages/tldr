# wc

> Hitung jumlah baris, kata, dan byte.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html>.

- Hitung jumlah baris dalam suatu berkas:

`wc {{[-l|--lines]}} {{jalan/menuju/berkas}}`

- Hitung jumlah kata dalam suatu berkas:

`wc {{[-w|--words]}} {{jalan/menuju/berkas}}`

- Hitung jumlah byte dalam suatu berkas:

`wc {{[-c|--bytes]}} {{jalan/menuju/berkas}}`

- Hitung jumlah karakter dalam suatu berkas (dengan memperhitungkan karakter multi-byte):

`wc {{[-m|--chars]}} {{jalan/menuju/berkas}}`

- Hitung jumlah baris, kata, dan byte dari `stdin`:

`{{find .}} | wc`

- Hitung jumlah karakter pada baris terpanjang:

`wc {{[-L|--max-line-length]}} {{jalan/menuju/berkas}}`
