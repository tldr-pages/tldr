# killall

> Kirim sinyal penghenti ke semua instansi proses berdasarkan nama (nama harus sama persis).
> Semua sinyal kecuali `SIGKILL` dan `SIGSTOP` dapat ditangkap oleh proses agar dapat berhenti dengan bersih.
> Informasi lebih lanjut: <https://manned.org/killall>.

- Hentikan proses menggunakan sinyal penghenti bawaan `SIGTERM` (terminate):

`killall {{nama_proses}}`

- Tampilkan daftar nama sinyal yang tersedia (untuk digunakan tanpa awalan `SIG`):

`killall {{[-l|--list]}}`

- Minta konfirmasi secara interaktif sebelum penghentian:

`killall {{[-i|--interactive]}} {{nama_proses}}`

- Hentikan proses menggunakan sinyal `SIGINT` (interrupt), yaitu sinyal yang sama dengan yang dikirim saat menekan `<Ctrl c>`:

`killall {{[-2|-SIGINT]}} {{nama_proses}}`

- Hentikan paksa proses:

`killall {{[-9|-SIGKILL]}} {{nama_proses}}`
