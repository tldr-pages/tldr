# uniq

> Tampilkan baris-baris unik dari masukan atau berkas.
> Karena perintah ini tidak mendeteksi baris berulang kecuali letaknya bersebelahan, baris-baris tersebut perlu diurutkan terlebih dahulu.
> Lihat juga: `sort`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/uniq-invocation.html>.

- Tampilkan setiap baris satu kali saja:

`sort {{jalan/menuju/berkas}} | uniq`

- Tampilkan hanya baris-baris yang unik:

`sort {{jalan/menuju/berkas}} | uniq {{[-u|--unique]}}`

- Tampilkan hanya baris yang berulang:

`sort {{jalan/menuju/berkas}} | uniq {{[-d|--repeated]}}`

- Tampilkan setiap baris satu kali saja tanpa membedakan huruf besar-kecil:

`sort {{jalan/menuju/berkas}} | uniq {{[-i|--ignore-case]}}`

- Tampilkan jumlah kemunculan setiap baris beserta baris tersebut:

`sort {{jalan/menuju/berkas}} | uniq {{[-c|--count]}}`

- Tampilkan jumlah kemunculan setiap baris, diurutkan dari yang paling sering muncul:

`sort {{jalan/menuju/berkas}} | uniq {{[-c|--count]}} | sort {{[-nr|--numeric-sort --reverse]}}`

- Bandingkan hanya 10 karakter pertama pada setiap baris untuk menentukan keunikan:

`sort {{jalan/menuju/berkas}} | uniq {{[-w|--check-chars]}} 10`

- Bandingkan teks setelah 5 karakter pertama pada setiap baris untuk menentukan keunikan:

`sort {{jalan/menuju/berkas}} | uniq {{[-s|--skip-chars]}} 5`
