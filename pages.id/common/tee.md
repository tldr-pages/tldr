# tee

> Baca dari `stdin` lalu tulis ke `stdout` dan ke berkas (atau perintah).
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html>.

- Salin `stdin` ke setiap berkas, dan juga ke `stdout`:

`echo "contoh" | tee {{jalan/menuju/berkas}}`

- Tambahkan ke akhir berkas yang diberikan, tanpa menimpa isinya:

`echo "contoh" | tee {{[-a|--append]}} {{jalan/menuju/berkas}}`

- Cetak `stdin` ke terminal, dan juga salurkan (pipe) ke program lain untuk diproses lebih lanjut:

`echo "contoh" | tee {{/dev/tty}} | {{xargs printf "[%s]"}}`

- Buat direktori bernama "contoh", hitung jumlah karakter dalam "contoh", lalu tulis "contoh" ke terminal:

`echo "contoh" | tee >(xargs mkdir) >(wc {{[-c|--bytes]}})`
