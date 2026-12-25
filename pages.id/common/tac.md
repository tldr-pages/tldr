# tac

> Tampilkan dan gabungkan berkas dengan urutan baris terbalik.
> Lihat juga: `cat`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/tac-invocation.html>.

- Gabungkan berkas tertentu dengan urutan terbalik:

`tac {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Tampilkan `stdin` dengan urutan terbalik:

`{{cat jalan/menuju/berkas}} | tac`

- Gunakan pemisah tertentu:

`tac {{[-s|--separator]}} {{pemisah}} {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Gunakan `regex` tertentu sebagai pemisah:

`tac {{[-r|--regex]}} {{[-s|--separator]}} {{pemisah}} {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`

- Letakkan pemisah sebelum setiap bagian, bukan sesudahnya:

`tac {{[-b|--before]}} {{[-s|--separator]}} {{pemisah}} {{jalan/menuju/berkas1 jalan/menuju/berkas2 ...}}`
