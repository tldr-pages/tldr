# sudo

> Jalankan satu perintah sebagai superuser atau pengguna lain.
> Lihat juga: `pkexec`, `run0`, `doas`.
> Informasi lebih lanjut: <https://www.sudo.ws/sudo.html>.

- Jalankan perintah sebagai superuser:

`sudo {{less /var/log/syslog}}`

- Sunting berkas sebagai superuser menggunakan editor bawaan Anda:

`sudo {{[-e|--edit]}} {{/etc/fstab}}`

- Jalankan perintah sebagai pengguna dan/atau grup lain:

`sudo {{[-u|--user]}} {{pengguna}} {{[-g|--group]}} {{grup}} {{id -a}}`

- Ulangi perintah terakhir dengan menambahkan `sudo` di depannya (hanya di Bash, Zsh, dll.):

`sudo !!`

- Buka shell bawaan dengan hak akses superuser lalu jalankan berkas-berkas khusus login (`.profile`, `.bash_profile`, dll.):

`sudo {{[-i|--login]}}`

- Buka shell bawaan dengan hak akses superuser tanpa mengubah lingkungan:

`sudo {{[-s|--shell]}}`

- Buka shell bawaan sebagai pengguna tertentu, dengan memuat lingkungan pengguna tersebut dan membaca berkas-berkas khusus login (`.profile`, `.bash_profile`, dll.):

`sudo {{[-i|--login]}} {{[-u|--user]}} {{pengguna}}`

- Tampilkan daftar perintah yang diizinkan (dan dilarang) bagi pengguna yang menjalankan perintah ini dalam format panjang:

`sudo {{[-ll|--list --list]}}`
