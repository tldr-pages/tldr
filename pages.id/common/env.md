# env

> Tampilkan lingkungan atau jalankan program di lingkungan yang dimodifikasi.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/env-invocation.html>.

- Tampilkan lingkungan:

`env`

- Jalankan program. Sering digunakan di skrip setelah shebang (#!) untuk mencari jalur menuju program:

`env {{program}}`

- Kosongkan lingkungan lalu jalankan program:

`env {{[-i|--ignore-environment]}} {{program}}`

- Hapus variabel dari lingkungan lalu jalankan program:

`env {{[-u|--unset]}} {{variabel}} {{program}}`

- Atur variabel lalu jalankan program:

`env {{variabel}}={{nilai}} {{program}}`

- Atur satu atau beberapa variabel lalu jalankan program:

`env {{variabel1=nilai variabel2=nilai variabel3=nilai ...}} {{program}}`

- Jalankan program dengan nama yang berbeda:

`env {{[-a|--argv0]}} {{nama_kustom}} {{program}}`
