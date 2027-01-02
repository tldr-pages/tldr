# timeout

> Jalankan perintah dengan batas waktu.
> Informasi lebih lanjut: <https://www.gnu.org/software/coreutils/manual/html_node/timeout-invocation.html>.

- Jalankan `sleep 10` dan hentikan setelah 3 detik:

`timeout 3s sleep 10`

- Kirim sinyal ke perintah setelah batas waktu habis (bawaan: `TERM`; gunakan `kill -l` untuk menampilkan daftar semua sinyal):

`timeout {{[-s|--signal]}} {{INT|HUP|KILL|...}} {{5s}} {{sleep 10}}`

- Kirim keluaran terperinci ke `stderr` yang menampilkan sinyal yang dikirim saat batas waktu habis:

`timeout {{[-v|--verbose]}} {{0.5s|1m|1h|1d|...}} {{perintah}}`

- Pertahankan status keluar perintah, baik batas waktu habis maupun tidak:

`timeout {{[-p|--preserve-status]}} {{1s|1m|1h|1d|...}} {{perintah}}`

- Kirim sinyal `KILL` secara paksa setelah durasi tertentu jika perintah mengabaikan sinyal awal saat batas waktu habis:

`timeout {{[-k|--kill-after]}} {{5m}} {{30s}} {{perintah}}`
