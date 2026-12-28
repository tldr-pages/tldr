# cut

> Potong kolom-kolom tertentu dari `stdin` atau berkas.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/cut-invocation.html>.

- Cetak karakter kelima pada setiap baris:

`{{perintah}} | cut {{[-c|--characters]}} 5`

- Cetak karakter kelima hingga kesepuluh pada setiap baris dari berkas tertentu:

`cut {{[-c|--characters]}} 5-10 {{jalan/menuju/berkas}}`

- Pecah setiap baris dalam berkas menjadi beberapa kolom berdasarkan pemisah, lalu cetak kolom kedua dan keenam (pemisah bawaan adalah `TAB`):

`cut {{[-f|--fields]}} 2,6 {{jalan/menuju/berkas}}`

- Pecah setiap baris berdasarkan pemisah tertentu, lalu cetak semua kolom mulai dari kolom kedua:

`{{perintah}} | cut {{[-d|--delimiter]}} "{{pemisah}}" {{[-f|--fields]}} 2-`

- Gunakan spasi sebagai pemisah dan cetak hanya 3 kolom pertama:

`{{perintah}} | cut {{[-d|--delimiter]}} " " {{[-f|--fields]}} -3`

- Cetak hanya baris-baris yang mengandung pemisah:

`{{perintah}} | cut {{[-d|--delimiter]}} "{{:}}" {{[-f|--fields]}} {{1}} {{[-s|--only-delimited]}}`

- Cetak kolom tertentu dari baris-baris yang diakhiri dengan `NUL`, bukan dengan baris baru:

`{{find . -print0}} | cut {{[-z|--zero-terminated]}} {{[-d|--delimiter]}} "{{/}}" {{[-f|--fields]}} {{2}}`
