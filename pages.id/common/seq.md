# seq

> Cetak deret angka ke `stdout`.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/seq-invocation.html>.

- Cetak deret dari 1 hingga 10:

`seq 10`

- Cetak deret dari 10 hingga 20:

`seq 10 20`

- Cetak setiap angka ketiga dari 5 hingga 20:

`seq 5 3 20`

- Cetak deret terbalik dari 10 hingga 1:

`seq 10 -1 1`

- Pisahkan keluaran dengan spasi, bukan baris baru:

`seq {{[-s|--separator]}} " " {{5 3 20}}`

- Atur lebar keluaran menjadi minimal 4 digit, dengan tambahan nol di depan jika perlu:

`seq {{[-f|--format]}} "%04g" {{5 3 20}}`

- Cetak semua angka dengan lebar yang sama:

`seq {{[-w|--equal-width]}} {{5 3 20}}`
