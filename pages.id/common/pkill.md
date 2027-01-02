# pkill

> Kirim sinyal ke proses berdasarkan nama.
> Umumnya digunakan untuk menghentikan proses.
> Informasi lebih lanjut: <https://manned.org/pkill>.

- Hentikan semua proses yang cocok:

`pkill "{{nama_proses}}"`

- Hentikan semua proses yang perintah lengkapnya cocok, bukan hanya nama prosesnya:

`pkill {{[-f|--full]}} "{{nama_perintah}}"`

- Hentikan paksa proses yang cocok (tidak dapat diblokir):

`pkill {{[-9|-SIGKILL]}} "{{nama_proses}}"`

- Kirim sinyal `SIGUSR1` ke proses yang cocok:

`pkill {{[-USR1|-SIGUSR1]}} "{{nama_proses}}"`

- Hentikan proses utama `firefox` untuk menutup peramban:

`pkill {{[-o|--oldest]}} "{{firefox}}"`
