# shuf

> Hasilkan permutasi acak.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/shuf-invocation.html>.

- Acak urutan baris dalam berkas lalu tampilkan hasilnya:

`shuf {{jalan/menuju/berkas}}`

- Tampilkan hanya 5 entri pertama dari hasilnya:

`shuf {{[-n|--head-count]}} 5 {{jalan/menuju/berkas}}`

- Tulis keluaran ke berkas lain:

`shuf {{jalan/menuju/berkas_masukan}} {{[-o|--output]}} {{jalan/menuju/berkas_keluaran}}`

- Hasilkan 3 angka acak dalam rentang 1-10 (inklusif, angka bisa berulang):

`shuf {{[-n|--head-count]}} 3 {{[-i|--input-range]}} 1-10 {{[-r|--repeat]}}`
