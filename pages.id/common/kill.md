# kill

> Kirim sinyal ke proses, biasanya untuk menghentikan proses tersebut.
> Semua sinyal kecuali `SIGKILL` dan `SIGSTOP` dapat ditangkap oleh proses agar dapat berhenti dengan bersih.
> Informasi lebih lanjut: <https://manned.org/kill.1posix>.

- Hentikan program menggunakan sinyal penghenti bawaan `SIGTERM` (terminate):

`kill {{id_proses}}`

- Tampilkan daftar nama sinyal yang tersedia (untuk digunakan tanpa awalan `SIG`):

`kill -l`

- Hentikan program menggunakan sinyal `SIGHUP` (hang up). Banyak daemon akan memuat ulang alih-alih berhenti:

`kill {{[-1|-SIGHUP]}} {{id_proses}}`

- Hentikan program menggunakan sinyal `SIGINT` (interrupt). Sinyal ini biasanya dipicu saat pengguna menekan `<Ctrl c>`:

`kill {{[-2|-SIGINT]}} {{id_proses}}`

- Minta sistem operasi untuk segera menghentikan program (program tidak diberi kesempatan untuk menangkap sinyal ini):

`kill {{[-9|-SIGKILL]}} {{id_proses}}`

- Minta sistem operasi untuk menjeda program hingga sinyal `SIGCONT` ("continue") diterima:

`kill {{[-STOP|-SIGSTOP]}} {{id_proses}}`

- Kirim sinyal `SIGUSR1` ke semua proses dengan GID (ID grup) tertentu:

`kill {{[-USR1|-SIGUSR1]}} -{{id_grup}}`
