# watch

> Jalankan program secara berkala dan pantau keluarannya dalam mode layar penuh.
> Informasi lebih lanjut: <https://manned.org/watch>.

- Jalankan perintah berulang kali dan tampilkan hasilnya:

`watch {{perintah}}`

- Jalankan ulang perintah setiap 60 detik:

`watch {{[-n|--interval]}} 60 {{perintah}}`

- Pantau ruang disk, dengan menyorot perbedaan saat muncul:

`watch {{[-d|--differences]}} df`

- Jalankan pipeline berulang kali dan tampilkan hasilnya:

`watch "{{perintah1}} | {{perintah2}} | {{perintah3}}"`

- Keluar dari `watch` jika keluaran yang terlihat berubah:

`watch {{[-g|--chgexit]}} {{lsblk}}`

- Tafsirkan karakter kontrol terminal:

`watch {{[-c|--color]}} {{ls --color=always}}`
