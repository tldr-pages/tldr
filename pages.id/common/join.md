# join

> Gabungkan baris-baris berdasarkan kolom yang sama dari dua berkas yang sudah diurutkan.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/join-invocation.html>.

- Gabungkan dua berkas berdasarkan kolom pertama (bawaan):

`join {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`

- Gabungkan dua berkas menggunakan koma (bukan spasi) sebagai pemisah kolom:

`join -t ',' {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`

- Gabungkan kolom ke-3 dari berkas1 dengan kolom ke-1 dari berkas2:

`join -1 {{3}} -2 {{1}} {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`

- Hasilkan satu baris untuk setiap baris berkas1 yang tidak memiliki pasangan:

`join -a {{1}} {{jalan/menuju/berkas1}} {{jalan/menuju/berkas2}}`

- Gabungkan berkas dari `stdin`:

`cat {{jalan/menuju/berkas1}} | join - {{jalan/menuju/berkas2}}`
