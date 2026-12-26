# yes

> Cetak sesuatu secara berulang-ulang.
> Perintah ini umumnya digunakan untuk menjawab "yes" pada setiap prompt dari perintah pemasangan (seperti `apt-get`).
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/yes-invocation.html>.

- Cetak `y` secara berulang-ulang:

`yes`

- Cetak nilai tertentu secara berulang-ulang:

`yes {{nilai}}`

- Terima semua prompt dari perintah `apt-get`:

`yes | sudo apt-get install {{program}}`

- Cetak baris baru secara berulang-ulang untuk selalu menerima pilihan bawaan dari suatu prompt:

`yes ''`
