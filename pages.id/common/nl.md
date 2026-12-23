# nl

> Beri nomor pada baris dari berkas atau dari `stdin`.
> Informasi lebih lanjut: <https://manned.org/nl.1p>.

- Beri nomor pada baris yang tidak kosong dalam berkas:

`nl {{jalan/menuju/berkas}}`

- Baca dari `stdin`:

`{{perintah}} | nl -`

- Beri nomor pada semu[a] baris [b]adan termasuk baris kosong, atau biarkan baris [b]adan tanpa [n]omor:

`nl -b {{a|n}} {{jalan/menuju/berkas}}`

- Beri nomor hanya pada baris [b]adan yang cocok dengan [p]ola `regex` dasar (BRE):

`nl -b p'FooBar[0-9]' {{jalan/menuju/berkas}}`

- Gunakan [i]nkremen tertentu untuk penomoran baris:

`nl -i {{inkremen}} {{jalan/menuju/berkas}}`

- Tentukan format penomoran baris menjadi rata kanan ([r]) atau rata kiri ([l]), baik dengan memasukkan nol di depan ([z]) atau tidak ([n]):

`nl -n {{rz|ln|rn}}`

- Tentukan lebar ([w]) penomoran baris (bawaan: 6):

`nl -w {{lebar_kolom}} {{jalan/menuju/berkas}}`

- Gunakan string tertentu untuk memisahkan [s] nomor baris dari barisnya (bawaan: `TAB`):

`nl -s {{pemisah}} {{jalan/menuju/berkas}}`
