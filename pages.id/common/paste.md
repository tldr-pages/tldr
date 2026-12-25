# paste

> Gabungkan baris-baris dari beberapa berkas.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/paste-invocation.html>.

- Gabungkan semua baris menjadi satu baris, menggunakan `TAB` sebagai pemisah:

`paste {{[-s|--serial]}} {{jalan/menuju/berkas}}`

- Gabungkan semua baris menjadi satu baris, menggunakan pemisah tertentu:

`paste {{[-s|--serial]}} {{[-d|--delimiters]}} {{pemisah}} {{jalan/menuju/berkas}}`

- Gabungkan dua berkas secara berdampingan, masing-masing dalam kolomnya sendiri, menggunakan `TAB` sebagai pemisah:

`paste {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`

- Gabungkan dua berkas secara berdampingan, masing-masing dalam kolomnya sendiri, menggunakan pemisah tertentu:

`paste {{[-d|--delimiters]}} {{pemisah}} {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`

- Gabungkan dua berkas, dengan baris yang ditambahkan secara bergantian:

`paste {{[-d|--delimiters]}} '\n' {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`
